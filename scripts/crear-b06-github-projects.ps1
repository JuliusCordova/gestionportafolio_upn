<#
.SYNOPSIS
  Crea o actualiza GitHub Projects v2 para B06 / Grupo 5 UPN.
.DESCRIPTION
  Requiere GitHub CLI gh >= 2.97 y autenticación del propietario JuliusCordova.
  Usa SOLO los issues existentes #2..#10 y no altera el estado abierto/cerrado
  de ningún issue; asume únicamente responsables con login provisto y verificado.
  Es idempotente para el Project por título; item-add puede avisar duplicado y continúa.
  El campo Estado en español debe seleccionarse como agrupación de la vista Board
  mediante la interfaz web. No inventa captura ni afirma cierre automático de #2.
.PARAMETER OliverLogin
  Login GitHub verdadero de Oliver (no correo).
.PARAMETER JorgeLogin
  Login GitHub verdadero de Jorge (no correo).
.PARAMETER NicolLogin
  Login GitHub verdadero de Nicol (no correo).
.PARAMETER OliverEmail
  Email de Oliver para intentar buscar su usuario si hizo PUBLICO ese correo en GitHub.
.PARAMETER JorgeEmail
  Email de Jorge para busqueda opcional de correo PUBLICO.
.PARAMETER NicolEmail
  Email de Nicol para busqueda opcional de correo PUBLICO.
#>
[CmdletBinding()]
param(
  [string]$OliverLogin = "",
  [string]$JorgeLogin = "",
  [string]$NicolLogin = "",
  [string]$OliverEmail = "",
  [string]$JorgeEmail = "",
  [string]$NicolEmail = ""
)
$ErrorActionPreference = 'Stop'
$owner = 'JuliusCordova'
$repo = 'JuliusCordova/gestionportafolio_upn'
$title = 'UPN Grupo 5 | ATLAS DataGob - Fase 1 Kanban'
$description = 'Control de evidencias del Grupo 5, informe final v2. Roles: Julio GP/arquitectura; Oliver funcional; Jorge QA; Nicol negocio/cambio.'
function Invoke-GhJson([string[]]$Arguments) {
  $result = & gh @Arguments
  if ($LASTEXITCODE -ne 0) { throw "gh fallo: $($Arguments -join ' ')" }
  return ($result | Out-String | ConvertFrom-Json)
}
function Invoke-Gh([string[]]$Arguments) {
  & gh @Arguments
  if ($LASTEXITCODE -ne 0) { throw "gh fallo: $($Arguments -join ' ')" }
}
if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
  throw 'Instala GitHub CLI: https://cli.github.com/ ; despues gh auth login'
}
Invoke-Gh -Arguments @('auth','status')
Write-Host 'Permisos: si Projects falla, ejecutar: gh auth refresh -s project'
$existing = Invoke-GhJson -Arguments @('project','list','--owner',$owner,'--format','json','--limit','100')
$project = @($existing.projects) | Where-Object { $_.title -eq $title } | Select-Object -First 1
if (-not $project) {
  $project = Invoke-GhJson -Arguments @('project','create','--owner',$owner,'--title',$title,'--format','json')
  Write-Host "Creado Project $($project.number)"
}
$number = [int]$project.number
if (-not $number) { throw 'El Project no tiene numero válido.' }
Invoke-Gh -Arguments @('project','edit',"$number",'--owner',$owner,'--description',$description,'--visibility','PUBLIC')
Invoke-Gh -Arguments @('project','link',"$number",'--owner',$owner,'--repo',$repo)
$fields = Invoke-GhJson -Arguments @('project','field-list',"$number",'--owner',$owner,'--format','json')
if (-not (@($fields.fields) | Where-Object { $_.name -eq 'Estado' })) {
  Invoke-Gh -Arguments @('project','field-create',"$number",'--owner',$owner,'--name','Estado','--data-type','SINGLE_SELECT','--single-select-options','Por hacer,En curso,Hecho')
}
# Estados documentales, no prueba de cierre de producto.
# Los issues #3 y #4 fueron cerrados SOLO COMO DEMO (RS), no intervencion real.
$statuses = [ordered]@{
  2='Por hacer'; 3='Hecho'; 4='Hecho'; 5='En curso'; 6='En curso';
  7='En curso'; 8='Por hacer'; 9='Por hacer'; 10='Por hacer'
}
foreach ($entry in $statuses.GetEnumerator()) {
  $n = [int]$entry.Key
  $issueUrl = "https://github.com/$repo/issues/$n"
  try {
    Invoke-Gh -Arguments @('project','item-add',"$number",'--owner',$owner,'--url',$issueUrl)
  } catch {
    Write-Host "Aviso al agregar #$n; verificando item existente: $($_.Exception.Message)"
  }
  Invoke-Gh -Arguments @('project','item-edit',"$number",'--owner',$owner,'--url',$issueUrl,'--field','Estado','--value',$entry.Value)
  Write-Host "Issue #$n -> $($entry.Value)"
}
# GitHub permite buscar usuarios por correo SOLO si es PUBLICO en el perfil.
# Si el correo es privado (lo habitual), la busqueda no revelara el login.
# No se publica ni almacena ningun correo en el repositorio.
function Resolve-GithubLogin([string]$ExplicitLogin, [string]$Email, [string]$Participant) {
  if (-not [string]::IsNullOrWhiteSpace($ExplicitLogin)) {
    return $ExplicitLogin.Trim().TrimStart('@')
  }
  if ([string]::IsNullOrWhiteSpace($Email)) { return "" }
  if ($Email -notmatch '^[^@\s]+@[^@\s]+\.[^@\s]+
# No se usan correos privados ni se modifican responsables de otros issues.
$owners = @(
  @{ id=8; login=$OliverLogin; name='Oliver' },
  @{ id=9; login=$JorgeLogin; name='Jorge' },
  @{ id=3; login=$NicolLogin; name='Nicol' },
  @{ id=4; login=$NicolLogin; name='Nicol' },
  @{ id=10; login=$NicolLogin; name='Nicol' }
)
foreach ($item in $owners) {
  if ([string]::IsNullOrWhiteSpace($item.login)) {
    Write-Host "Asignacion #$($item.id) a $($item.name): omitida (login no proporcionado)."
    continue
  }
  $login = $item.login.Trim().TrimStart('@')
  if ($login -notmatch '^[A-Za-z0-9][A-Za-z0-9-]{0,38}$') { throw "Login GitHub invalido: $login" }
  # Evita atribuir tareas a identidades inexistentes; comprueba cuenta.
  Invoke-Gh -Arguments @('api',"users/$login",'--silent')
  Invoke-Gh -Arguments @('issue','edit',"$($item.id)",'-R',$repo,'--add-assignee',$login)
  Write-Host "Issue #$($item.id) -> @$login"
}
$summary = Invoke-GhJson -Arguments @('project','view',"$number",'--owner',$owner,'--format','json')
$projectUrl = $summary.url
if (-not $projectUrl) { $projectUrl = "https://github.com/users/$owner/projects/$number" }
Write-Host ""
Write-Host "PROJECT CREADO / CONFIGURADO: $projectUrl"
Write-Host "PASO VISUAL: abrir el Project, cambiar vista a Board y agrupar por campo 'Estado'."
Write-Host "PASO EVIDENCIA: tomar captura de Board con 9 tarjetas; anotar URL en informe v2 seccion 14.1."
Write-Host "PASO CIERRE: cerrar issue #2 SOLO despues de comprobar Board, asignaciones y captura."
) {
    throw "Formato de correo invalido para $Participant"
  }
  # Search index only covers emails made public by the owners of those accounts.
  $query = "$Email in:email"
  $result = Invoke-GhJson -Arguments @('api','-X','GET','search/users','-f',"q=$query",'-f','per_page=2')
  if ($result.total_count -ne 1) {
    Write-Warning ("No se pudo asociar univocamente el correo privado de " + $Participant +
      " con una cuenta GitHub. Usa -" + $Participant + "Login con el login real.")
    return ""
  }
  return [string]$result.items[0].login
}
$OliverLogin = Resolve-GithubLogin $OliverLogin $OliverEmail "Oliver"
$JorgeLogin = Resolve-GithubLogin $JorgeLogin $JorgeEmail "Jorge"
$NicolLogin = Resolve-GithubLogin $NicolLogin $NicolEmail "Nicol"

# Solo usar logins que el usuario confirmó; gh comprueba permisos de asignación.
# No se usan correos privados ni se modifican responsables de otros issues.
$owners = @(
  @{ id=8; login=$OliverLogin; name='Oliver' },
  @{ id=9; login=$JorgeLogin; name='Jorge' },
  @{ id=3; login=$NicolLogin; name='Nicol' },
  @{ id=4; login=$NicolLogin; name='Nicol' },
  @{ id=10; login=$NicolLogin; name='Nicol' }
)
foreach ($item in $owners) {
  if ([string]::IsNullOrWhiteSpace($item.login)) {
    Write-Host "Asignacion #$($item.id) a $($item.name): omitida (login no proporcionado)."
    continue
  }
  $login = $item.login.Trim().TrimStart('@')
  if ($login -notmatch '^[A-Za-z0-9][A-Za-z0-9-]{0,38}$') { throw "Login GitHub invalido: $login" }
  # Evita atribuir tareas a identidades inexistentes; comprueba cuenta.
  Invoke-Gh -Arguments @('api',"users/$login",'--silent')
  Invoke-Gh -Arguments @('issue','edit',"$($item.id)",'-R',$repo,'--add-assignee',$login)
  Write-Host "Issue #$($item.id) -> @$login"
}
$summary = Invoke-GhJson -Arguments @('project','view',"$number",'--owner',$owner,'--format','json')
$projectUrl = $summary.url
if (-not $projectUrl) { $projectUrl = "https://github.com/users/$owner/projects/$number" }
Write-Host ""
Write-Host "PROJECT CREADO / CONFIGURADO: $projectUrl"
Write-Host "PASO VISUAL: abrir el Project, cambiar vista a Board y agrupar por campo 'Estado'."
Write-Host "PASO EVIDENCIA: tomar captura de Board con 9 tarjetas; anotar URL en informe v2 seccion 14.1."
Write-Host "PASO CIERRE: cerrar issue #2 SOLO despues de comprobar Board, asignaciones y captura."
