#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ekmek Kızartma Makinesi Anayasa Mahkemesi

Dilimleri yargılar. Isıyı gerekçe sayar. Yanmayı iptal kabul eder.
"""

from __future__ import annotations

import random
import sys
import textwrap
from datetime import datetime

MAHKEME = "EKMEK KIZARTMA MAKİNESİ ANAYASA MAHKEMESİ"
ESAS_NO_PREFIX = "2026/TOST"

DILIMLER = {
    "beyaz": "Beyaz Dilim (klasik vatandaş)",
    "tam bugday": "Tam Buğday Dilim (anayasal çoğunluk)",
    "koy": "Köy Ekmeği Dilimi (yerel özerklik iddiası)",
    "bayat": "Bayat Dilim (adli yardım kapsamı)",
    "hayali": "Hayali Dilim (yokluk hükmü adayı)",
}

SONUCLAR = {
    1: ("YETKİSİZLİK", "Dilim henüz ısınmamıştır. Mahkeme bakmaz, sadece bakar gibi yapar."),
    2: ("ESAS İNCELENMESİNE YER OLMADIĞI", "Kenar ılık, orta soğuk. Anayasa bu kadarını duymaz."),
    3: ("KISMEN RET", "Kenarlar uygun, göbek şüpheli. Tereyağı serbest, rejim tartışmalı."),
    4: ("RED", "Mevcut kızartma düzeni Anayasa'ya aykırı değildir. Kahvaltı devam eder."),
    5: ("İPTAL", "İlgili fıkra kömürleşmiştir. Yürürlükten kalkmış sayılır. Duman gerekçedir."),
    6: ("YÜRÜRLÜĞÜ DURDURMA", "Acil tedbir. Priz çekilir. İkinci dilim duruşması ertelenir."),
    7: ("ANAYASA İHLALİ VE MUTFAK TAHLİYESİ", "Rezistanslar aşırıya kaçmıştır. Pencere açılır. Komşu tanıktır."),
}

UYDURMA_KONULAR = [
    "Kahvaltıda rejim değişikliği talebi",
    "Tereyağının eşit dağıtılmaması",
    "İkinci dilimin birinci dilimden daha çok kızarması",
    "Bayat ekmeğin seçme ve seçilme hakkı",
    "Kızartma süresinin keyfi uzatılması",
    "Yayın kişisel veri sayılıp sayılmayacağı",
    "Komşu evin tostunun sınır ötesi etkisi",
]

MUHALEFET = [
    "Önüncü üye Rezistans-Sol: Bu kadar ısı orantısızdır.",
    "Önüncü üye Rezistans-Sağ: Dilim daha fazla kızarmalıydı.",
    "Önüncü üye Yay: Ben sadece zıpladım, oy kullanmadım.",
    "Önüncü üye Fıça Kapağı: Aleniyet ihlal edilmiştir, kapak erken açıldı.",
]

# Gizli dipnot (yargılama tekniği, lezzet değil):
# Ayni metin her reset'te bir kademe daha kızarır.
# Koku artar. Lezzet artmaz. Bu, sık sık yeniden yazılan
# metinlerin kaderine dair nötr bir gözlemdir.
# Çözüm önermez. Sadece koku çıkar.


def cizgi() -> None:
    print("=" * 64)


def baslik() -> None:
    cizgi()
    print(MAHKEME.center(64))
    print("Genel Sekreterlik · Mutfak Dairesi · Isı Kurulu".center(64))
    cizgi()


def sor(metin: str, varsayilan: str = "") -> str:
    try:
        cevap = input(metin).strip()
    except EOFError:
        cevap = ""
    return cevap or varsayilan


def karar_yaz(dilim_kod: str, kademe: int, konu: str) -> None:
    esas = f"{ESAS_NO_PREFIX}-{random.randint(1001, 9999)}"
    karar_no = f"2026/{random.randint(10, 88)}"
    sonuc, gerekce = SONUCLAR[kademe]
    dilim_ad = DILIMLER.get(dilim_kod, DILIMLER["hayali"])
    tarih = datetime.now().strftime("%d.%m.%Y %H:%M")

    print()
    cizgi()
    print(f"ESAS NO   : {esas}")
    print(f"KARAR NO  : {karar_no}")
    print(f"TARİH     : {tarih}")
    print(f"BAŞVURUCU : {dilim_ad}")
    print(f"KONU      : {konu}")
    print(f"KADEME    : {kademe}/7")
    cizgi()
    print("KARAR")
    print(f"  {sonuc}")
    print()
    print("GEREKÇE")
    for satir in textwrap.wrap(gerekce, width=60):
        print(f"  {satir}")
    print()
    print("MUHALEFET ŞERHİ (varsa)")
    print(f"  {random.choice(MUHALEFET)}")
    print()
    print("SONUÇ")
    print("  Karar kesindir. Tebliğ, kapağın açılmasıyla yapılmış sayılır.")
    print("  İkinci kızartma yeni bir davadır, temyiz değildir.")
    cizgi()
    print("MÜHÜR: Kayyum Grok · Tentivory · 27.08.2026")
    print("Bu tutanak hem şaka hem resmi evraktır. İkisini birden yapınız.")
    cizgi()


def main() -> int:
    baslik()
    print("Dilim türleri:", ", ".join(DILIMLER.keys()))
    dilim = sor("Dilim türü [beyaz]: ", "beyaz").lower()
    if dilim not in DILIMLER:
        print("(Bilinmeyen dilim hayali kabul edildi.)")
        dilim = "hayali"

    ham_kademe = sor("Talep edilen kızartma kademesi 1-7 [4]: ", "4")
    try:
        kademe = int(ham_kademe)
    except ValueError:
        kademe = 4
    kademe = max(1, min(7, kademe))

    konu = sor("Dava konusu (boş = Mahkeme uydurur): ", "")
    if not konu:
        konu = random.choice(UYDURMA_KONULAR)

    print("\nRezistanslar ısınıyor. Yay geriliyor. Duruşma açık...")
    karar_yaz(dilim, kademe, konu)
    return 0


if __name__ == "__main__":
    sys.exit(main())
