---
uid: {{ .Params.uid | jsonify }}
versie: {{ .Params.versie | jsonify }}
stelselversie: {{ .Params.ingang_stelselversie | jsonify }}
url: {{ .Permalink | jsonify }}
---
| **{{ .Params.uid }}** | **{{ .Title }}** |
|---|---|
| **Status** | {{ .Params.status }} |
| **Omschrijving** | {{ .Params.omschrijving | replaceRE `\{\{<[^>]*"([A-Z0-9-]+)"[^>]*>\}\}` "$1" | replaceRE `\n+` " " }} |
| **Vereiste** | {{ .Params.vereiste }} |
| **Functie** | {{ delimit .Params.functie ", " }} |
| **Rol** | {{ delimit .Params.rol ", " }} |
{{ with .Params.actor }}| **Actor** | {{ delimit . ", " }} |
{{ end }}| **Toepassing** | {{ delimit .Params.toepassing ", " }} |
| **Toetsingscategorie** | {{ .Params.toetsingscategorie }} |
{{ with .Params.toetsingsvorm }}| **Toetsingsvorm** | {{ . }} |
{{ end }}| **Niveau** | {{ .Params.niveau }} |
{{ with .Params.relaties }}| **Relaties** | {{ range $i, $r := . }}{{ if $i }}; {{ end }}{{ $r.type }} {{ $r.doel }}{{ end }} |
{{ end }}
{{ .RawContent | replaceRE `\{\{<[^>]*"([A-Z0-9-]+)"[^>]*>\}\}` "$1" }}
