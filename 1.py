class Parsing:
    def __init__(self, lines):
        self.lines = lines
        self.pos = 0

    def skip_empty_lines(self):
        while self.pos < len(self.lines) and self.lines[self.pos] in [' ', '\t', '\n', '\r']:
            self.pos += 1
            
    def parse_key_value(self, line):
        parts = line.split(':', 1)
        key = parts[0].strip()
        value = parts[1].strip()
        return key, value
      
    def parse_dict(self):
        line = self.lines[self.pos].strip()
        dict = {}
        self.pos += 1
        while self.pos < len(self.lines):
            line = self.lines[self.pos].strip()
            if line == '':
                break
            if ':' in line:
                key, value = self.parse_key_value(line)
                dict[key] = value
            else:
                pass
            self.pos += 1
        return dict

    def parse_list(self):
        result = []
        self.skip_empty_lines()
        while self.pos < len(self.lines):
            line = self.lines[self.pos].strip()
            if line[0]=='-':
                item = self.parse_dict()
                result.append(item)
            else:
                break
            self.pos += 1
            self.skip_empty_lines()
        return result


def main():
    import pickle
    with open('schedule1.yaml', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    parser = Parsing(lines)
    schedule = parser.parse_list()
    binary_data = pickle.dumps(schedule)
    with open('schedule.bin', 'wb') as f:
        f.write(binary_data)
    print("Парсинг завершён, данные сериализованы в schedule.bin.")

main()    

import pickle
with open('schedule.bin', 'rb') as f:
    schedule = pickle.load(f)
print(schedule)


with open('schedule.bin', 'rb') as f:
    binary_data = f.read()
binary_str = ''.join(f'{byte:08b}' for byte in binary_data)
print(binary_str)
