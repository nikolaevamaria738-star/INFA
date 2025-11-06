# Преобразование schedule в schedule.html
def bin_to_html_text(input_file='schedule.bin', output_file='schedule.html'):
    with open(input_file, 'rb') as f:
        content = f.read()
    text = content.decode('utf-8', errors='replace')

    html = f"""
    <title>Расписание</title>
    <text>{text}</text>
</html>"""

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f"Файл успешно преобразован: {output_file}")


# Запуск
bin_to_html_text()

with open("schedule.html", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

