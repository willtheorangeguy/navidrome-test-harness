set -eu
nd=/app/navidrome
uid=$("$nd" user list | awk -F, '$2=="orbit"{print $1}')
test -n "$uid"
"$nd" plugin rescan
"$nd" plugin validate /plugins/orbit.ndp
"$nd" plugin edit orbit --users "$uid"
"$nd" plugin enable orbit
