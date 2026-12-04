import os

def main() -> None:
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    TEXT = """Di atap gedung tua, Raka membetulkan antena radio yang berkarat. Angin hujan semakin kencang. Ia mencari frekuensi stasiun musik yang sudah tutup sepuluh tahun lalu. Bunyi statis memenuhi kepalanya. Tiba-tiba, antara dua bunyi gesekan pelan, ia mendengar tegurannya. Suara itu menyebut nama ibundanya. Keringat dingin membasahi punggungnya. Ia menekan tombol mic. "Ibu?" jawabnya gemetar. Di seberang, terdengar tawa kecil yang hanya pernah didengarnya saat kecil. Raka menangis, bukan karena takut, namun karena kerinduan yang mematuhi waktu."""

    with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(TEXT)

if __name__ == '__main__':
    main()
