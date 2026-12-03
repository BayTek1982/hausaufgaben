# Baut index.html (Webseite) aus app.html (gleiche Quelle wie das Artefakt)
s=open('app.html',encoding='utf-8').read()
head='''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Hausaufgaben-Coach ohne Schummeln: Rückfragen und gestufte Tipps statt fertiger Lösungen. Mathe Klasse 3–7, Rechtschreibung, Grammatik. Alle Daten bleiben auf dem Gerät.">
<meta name="theme-color" content="#090d12">
<link rel="manifest" href="manifest.json">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Hausaufgaben">
'''
s=s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
i=s.index('</style>')+len('</style>')
open('index.html','w',encoding='utf-8').write(head+s[:i]+'\n</head>\n<body>\n'+s[i:]+'\n</body>\n</html>\n')
