import smtplib
from email.message import EmailMessage
from pathlib import Path


def saada_email(
    saatja_email,
    salasõna,
    saaja_email,
    teema,
    html_fail,
    pildi_fail
):
    msg = EmailMessage()
    msg["From"] = saatja_email
    msg["To"] = saaja_email
    msg["Subject"] = teema

    # HTML sisu
    html_path = Path(html_fail).resolve()
    html_sisu = html_path.read_text(encoding="utf-8")
    msg.add_alternative(html_sisu, subtype="html")

    # Pildi lugemine (absoluutne tee)
    pildi_path = Path(pildi_fail).resolve()

    if not pildi_path.exists():
        raise FileNotFoundError(f"Pildifaili ei leitud: {pildi_path}")

    with pildi_path.open("rb") as img:
        img_data = img.read()

    # Lisa pilt HTML-i sisse
    msg.get_payload()[0].add_related(
        img_data,
        maintype="image",
        subtype="jpeg",
        cid="pilt1"
    )

    # Gmail SMTP
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(saatja_email, salasõna)
        server.send_message(msg)

    print("E-kiri saadetud edukalt!")


if __name__ == "__main__":
    saada_email(
        saatja_email="kuttimrasmus@gmail.com",
        salasõna="WF SV RM SA NN VC JF SV".replace(" ", ""),
        saaja_email="rassukyttim@gmail.com",
        teema="HTML e-kiri Pythonist",
        html_fail="kiri.html",
        pildi_fail=r"C:\Users\opilane\source\repos\E-mail1\pilt.jpg"
    )
