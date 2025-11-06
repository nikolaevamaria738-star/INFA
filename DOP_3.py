import pickle

def bin_to_xml(bin_file='schedule.bin', xml_file='schedule.xml'):
    with open(bin_file, 'rb') as f:
        data = pickle.load(f)
    def escape_xml(text):
#Экранирование спецсимволов XML 
        if isinstance(text, (int, float)):
            text = str(text)
        return (text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&apos;'))

    def dict_to_xml(d, prob = 2):
        xml_lines = []
        spaces = ' ' * prob
        for key, value in d.items():
            if isinstance(value, dict):
                xml_lines.append(f"{spaces}<{key}>")
                xml_lines.extend(dict_to_xml(value, prob + 2))
                xml_lines.append(f"{spaces}</{key}>")
            elif isinstance(value, (str, int, float)):
                safe_value = escape_xml(value)
                xml_lines.append(f"{spaces}<{key}>{safe_value}</{key}>")
        return xml_lines

    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>' #XML-декларация
                 ,'<schedule>']
    
    # Обрабатываем каждую запись (предполагается, что data — список)
    if isinstance(data, list):
        for item in data:
            if isinstance(item, dict):
                xml_lines.append('  <pair>')
                xml_lines.extend(dict_to_xml(item, prob =4))
                xml_lines.append('  </pair>')

    xml_lines.append('</schedule>')


    with open(xml_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(xml_lines))

    print(f"Файл успешно преобразован: {xml_file}")


if __name__ == "__main__":
    bin_to_xml()
