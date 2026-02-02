from . import elements as e

# ADD STYLE CLASSES AND BETTER STYLING, ;;color=blue, centred, block,numbered;;

class GlyphParser:
    def __init__(self):
        self.lines = []

        self.tags = {
            "\\head": [e.Header, 1],
            "\\subsubsubsubsub": [e.Header, 6],
            "\\subsubsubsub": [e.Header, 5],
            "\\subsubsub": [e.Header, 4],
            "\\subsub": [e.Header, 3],
            "\\sub": [e.Header, 2],
            "\\math": [e.Math],
            "\\startList": [e.StartList],
            "\\item": [e.Item],
            "\\endList": [e.EndList],
        }
    
    def parse_file(self, filename):
        with open(filename, 'r') as f:
            lines = f.read().splitlines()

        for line in lines:
            self.process_line(line)

        return self.lines
    
    def process_line(self,line):
        if not line.strip(): 
            return
        
        found_tag = False

        for tag in self.tags:
            if line.startswith(tag):
                if self.tags[tag][0] == e.Header:
                    found_tag = True
                    params,content = self.parse_line(line, tag)
                    element = e.Header(content, params, self.tags[tag][1])
                    self.lines.append(element.to_html())
                    break
                else:
                    found_tag = True
                    params, content = self.parse_line(line, tag)
                    element = self.tags[tag][0](content, params)
                    self.lines.append(element.to_html())

        if found_tag == False and line.startswith('\\'):
            params, content = self.parse_line(line, '\\')
            element = e.Paragraph(content, params)
            self.lines.append(element.to_html())
        elif found_tag == False:
            params, content = self.parse_line(line, '')
            element = e.Paragraph(content, params)
            self.lines.append(element.to_html())


    def parse_line(self, line, tag):
        params = None
        end_params = 0

        # get the length of the tag that was used
        tag_length = len(tag)

        if len(line) >= len(tag):
            if line[len(tag)] == '[': # We have parameters
                end_params = line.find(']', tag_length)
                if end_params != -1:
                    params = line[tag_length +1 : end_params]
                    content_start = tag_length + len(params) + 2
                else: 
                    params = ""
                    content_start = tag_length
            else:
                content_start = tag_length
        else:
            content_start = tag_length

        return params, line[content_start:]

