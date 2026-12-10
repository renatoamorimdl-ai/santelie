# santelie

Site principal da Santeliê (santelie.com.br). A rota `/hands-on` e a pasta `/assets/` são servidas por rewrite do projeto `hands-on-santelie` (Vercel), por isso **não usar `/assets/` neste site**.

A página `/restaura-posteriores/` é a pasta `restaura-posteriores/` deste repositório, publicada direto por este projeto (não há redirecionamento). O projeto `restaura-posteriores` na Vercel publica a mesma pasta no endereço `restaura-posteriores.vercel.app`. Páginas dentro de pastas levam uma cópia dos ícones na própria pasta.

## Ícone de aba (favicon)

Os ícones ficam na raiz: `favicon.ico` (16/32/48), `favicon-32.png`, `icon-192.png` e `apple-touch-icon.png`. São o monograma "S" da logo, em bege (#DFDCD8) sobre fundo preto.

Toda página nova deve ter, dentro do `<head>`:

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

Páginas hospedadas em outro projeto da Vercel (como o Hands On) levam uma cópia dos 4 arquivos na própria pasta de assets, para o ícone também aparecer no endereço `.vercel.app`.

Para regerar os ícones: `python3 tools/gerar_favicons.py simbolo.png pasta_de_saida simbolo` (arquivo só com o símbolo; sem o 3º argumento o script recorta o monograma de uma logo horizontal). Requer Pillow. Os ícones atuais saíram do arquivo `Logo Santeliê - Símbolo.png` (4500 px), que não está neste repositório.
