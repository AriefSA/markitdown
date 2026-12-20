"""Ubah PDF jadi Markdown. Dijalankan lewat PDF-ke-Markdown.bat."""

import sys
from pathlib import Path

from markitdown import MarkItDown


def pilih_file():
    """Buka jendela pilih file (dipakai kalau tidak ada PDF yang diseret)."""
    import tkinter
    from tkinter import filedialog

    root = tkinter.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    paths = filedialog.askopenfilenames(
        title="Pilih PDF yang mau diubah ke Markdown",
        filetypes=[("PDF", "*.pdf")],
    )
    root.destroy()
    return list(paths)


def nama_hasil(pdf):
    """nama.md di folder yang sama; file lama tidak pernah ditimpa."""
    hasil = pdf.with_suffix(".md")
    nomor = 2
    while hasil.exists():
        hasil = pdf.with_name(f"{pdf.stem} ({nomor}).md")
        nomor += 1
    return hasil


def main():
    paths = sys.argv[1:] or pilih_file()
    if not paths:
        print("Tidak ada file yang dipilih.")
        return 0

    converter = MarkItDown()
    gagal = 0
    for path in map(Path, paths):
        if path.suffix.lower() != ".pdf":
            print(f"DILEWATI (bukan PDF): {path}")
            gagal += 1
            continue
        try:
            teks = converter.convert_local(path).markdown
            if not teks.strip():
                print(f"KOSONG: {path.name} tidak punya teks (mungkin hasil scan).")
                gagal += 1
                continue
            hasil = nama_hasil(path)
            hasil.write_text(teks, encoding="utf-8")
            print(f"SELESAI: {hasil}")
        except Exception as error:
            print(f"GAGAL: {path.name}: {error}")
            gagal += 1
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
