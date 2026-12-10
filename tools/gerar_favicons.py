"""Gera os ícones de aba da Santeliê a partir do monograma da logo.
Uso: python3 gerar_favicons.py <logo.webp> <pasta_saida>        (recorta o monograma da logo horizontal)
     python3 gerar_favicons.py <simbolo.png> <pasta_saida> simbolo  (arquivo já é só o símbolo, com transparência)
Fundo preto (#000, cor da marca) + monograma bege. Saídas:
favicon.ico (16/32/48), favicon-32.png, icon-192.png, apple-touch-icon.png (180)."""
import sys
from PIL import Image

logo = Image.open(sys.argv[1]).convert("RGBA")
out = sys.argv[2]
if len(sys.argv) > 3 and sys.argv[3] == "simbolo":
    simbolo = logo                                   # arquivo só do símbolo
else:
    simbolo = logo.crop((0, 0, 113, logo.height))    # monograma; a letra S do nome começa na coluna 113
bbox = simbolo.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
simbolo = simbolo.crop(bbox)

from PIL import ImageFilter

def engrossar(img, k):
    """Dilata o símbolo (k ímpar, em px da logo) para os traços finos sobreviverem em 16-48 px."""
    a = img.getchannel("A").filter(ImageFilter.MaxFilter(k))
    cor = Image.new("RGBA", img.size, (223, 220, 216, 255))   # bege da marca #DFDCD8
    cor.putalpha(a)
    return cor

def icone(tam, ocupa, grosso=0):
    """tam = lado do quadrado; ocupa = fração da altura que o símbolo preenche; grosso = dilatação (0 = original)."""
    ss = 4                                           # supersampling para bordas limpas
    T = tam * ss
    tela = Image.new("RGBA", (T, T), (0, 0, 0, 255))
    h = int(T * ocupa)
    if grosso:
        # a dilatação é calibrada para um símbolo de 179 px de altura; escala para 716 px (4x) e ajusta o kernel
        ref = simbolo.resize((round(simbolo.width * 716 / simbolo.height), 716), Image.LANCZOS)
        fonte = engrossar(ref, grosso * 4 + 1)
    else:
        fonte = simbolo
    w = round(fonte.width * h / fonte.height)
    s = fonte.resize((w, h), Image.LANCZOS)
    tela.alpha_composite(s, ((T - w) // 2, (T - h) // 2))
    return tela.resize((tam, tam), Image.LANCZOS).convert("RGB")

icone(32, 0.88, grosso=5).save(f"{out}/favicon-32.png", optimize=True)
icone(192, 0.78).save(f"{out}/icon-192.png", optimize=True)
icone(180, 0.68).save(f"{out}/apple-touch-icon.png", optimize=True)   # iOS aplica cantos arredondados; mais respiro
frames = [icone(16, 0.90, grosso=9), icone(32, 0.88, grosso=5), icone(48, 0.86, grosso=3)]
frames[2].save(f"{out}/favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=[frames[0], frames[1]])
print("ok", bbox)
