<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-feature-sunset-deprecation-plan.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-feature-sunset-deprecation-plan'
)

$ErrorActionPreference = 'Stop'
$SkillId = '268'
$SkillSlug = 'pmg-feature-sunset-deprecation-plan'
$RepoUrl = 'https://github.com/vbc-official/pmg-feature-sunset-deprecation-plan.git'

$RequiredInputs = @(
    @{ Field = 'Feature & Maintenance Cost'; Detail = 'What is being sunset, why it is costly or obsolete, and what replaces it (if anything).' },
    @{ Field = 'Active Usage & Revenue Exposure'; Detail = 'Count of active accounts/users in the last 90 days, API call volume, and total ARR tied to those accounts.' },
    @{ Field = 'Contractual / SLA Commitments'; Detail = 'Enterprise contract terms, API deprecation policies, or compliance data-retention obligations.' },
    @{ Field = 'Target Sunset Date'; Detail = 'Desired end-of-life (EOL) date and engineering cleanup timeline.' }
)
$Checklist = @(
    '90-day usage and ARR exposure audit of affected accounts.',
    'Step-by-step customer migration guide and data export path.',
    'Phased deprecation timeline (Hide -> Announce -> Warn -> Soft Disable -> Hard Delete).',
    'Targeted email, in-app banner, and CS outreach scripts.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Gracefully Deprecating Legacy Features Without Breaking Trust'
            Category = 'Product Management & Agile'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
