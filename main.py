import os

STORY_LINES = [
    "Hujan yang Naik ke Langit",
    "",
    "Di Kota Hujan, hujan tidak jatuh—ia naik. Tiap pagi Rara, sepuluh tahun, membuka bengkel payungnya di trotoar pasar, membalik payung bocor untuk menangkap hujan yang melesat naik.",
    "",
    "Satu payung tak pernah ia perbaiki: payung merah Ibu, robek sejak Ibu pergi ke Kota Langit tiga tahun lalu. Tiap sore ia menatap rel di awan, menunggu kereta Ibu turun—tak pernah turun.",
    "",
    "Sore itu badai naik. Hujan melesat begitu deras hingga payung-payung beterbangan—payung merah Ibu ikut terseret ke awan. Rara mengejarnya, sandal lepas sebelah, melompat dari gerobak bakso ke atap kios dan menangkap gagangnya. Di balik awan, kereta Kota Langit berhenti; Ibu melambai, melempar pesawat kertas.",
    "",
    "Rara menangkapnya. Isinya: \"Ibu pulang musim kemarau. Jaga payung Ibu.\"",
    "",
    "Rara tersenyum. Ia membuka payung merah itu menghadap ke bawah; hujan yang naik menyembur jadi air mancur kecil. Anak-anak pasar berlari datang, menari di bawahnya. Rara ikut menari, payung merah berputar di tangannya.",
]

def main():
    text = "\n".join(STORY_LINES)
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
