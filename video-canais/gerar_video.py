"""Gera o vídeo do anúncio Rumera Canais (1920x1080, 25 fps, 35 s, sem áudio).

Uso:  python3 gerar_video.py
Saída: rumera-canais-35s.mp4 nesta pasta.
As telas da REDE VIRTUAL ficam em telas/ (capturadas de https://redevirtualia.com.br/).
"""
import asyncio, pathlib
import cv2, numpy as np
from playwright.async_api import async_playwright

PASTA = pathlib.Path(__file__).resolve().parent
FPS, DUR, W, H = 25, 35.0, 1920, 1080
SAIDA = PASTA / "rumera-canais-35s.mp4"


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await b.new_page(viewport={"width": W, "height": H})
        await pg.goto((PASTA / "cenas.html").as_uri(), wait_until="networkidle")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(800)
        vw = None
        for codec in ("avc1", "mp4v"):
            vw = cv2.VideoWriter(str(SAIDA), cv2.VideoWriter_fourcc(*codec), FPS, (W, H))
            if vw.isOpened():
                print("codec:", codec)
                break
        n = int(FPS * DUR)
        for f in range(n):
            await pg.evaluate(f"render({f / FPS})")
            png = await pg.screenshot(type="jpeg", quality=92)
            vw.write(cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR))
            if f % 125 == 0:
                print(f"{f}/{n}")
        vw.release()
        # quadros de conferência
        for t in (2, 7.5, 12, 15, 18, 25, 32):
            await pg.evaluate(f"render({t})")
            await pg.screenshot(path=str(PASTA / f"quadro-{t:04.1f}s.jpg"), type="jpeg", quality=80)
        await b.close()
    print("ok:", SAIDA)

asyncio.run(main())
