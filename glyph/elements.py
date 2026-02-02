# define all the elements here, and properly format them for HTML


class Element:
    def __init__(self, content, params=None):
        self.raw_content = content
        self.raw_params = params
        self.content = self.parse_text(content)
        self.params = self.parse_params(params)
        self.link = None

    def parse_text(self, contents):
        contents = contents.replace('{', '', 1)
        i = contents.rfind('}')
        if i != -1:
            contents = contents[:i] + contents[i+1:]
        if '\\b' in contents:
            contents = contents.replace('\\b', '<br>')

        if '||' in contents:
            count = 0
            while '||' in contents:
                if count % 2 == 0:
                    contents = contents.replace('||', '<strong>', 1)
                else:
                    contents = contents.replace('||', '</strong>', 1)
                count+=1

        if '__' in contents:
            count = 0
            while '__' in contents:
                if count % 2 == 0:
                    contents = contents.replace('__', '<u>', 1)
                else:
                    contents = contents.replace('__', '</u>', 1)
                count+=1

        if '//' in contents:
            count = 0
            while '//' in contents:
                if count % 2 == 0:
                    contents = contents.replace('//', '<em>', 1)
                else:
                    contents = contents.replace('//', '</em>', 1)
                count+=1


        return contents

    def parse_params(self, params):
        param_classes = ['center', 'right', 'left', 'n']
        elClasses= []
        elStyles = []
        if params == None:
            return ""
        params_list = params.split(',')

        for param in params_list:
            if param.strip() in param_classes:
                elClasses.append(param.strip())

        for param in params_list:
            if param.strip().startswith('colour='):
                elStyles.append(f"color:{param.split('=')[1]};")


        formatted_params = "class='"

        for i in elClasses:
            formatted_params += f"{i} "
        
        formatted_params += "' style='"

        for i in elStyles:
            formatted_params += f"{i}"

        formatted_params += "'"

        return formatted_params


    def to_html(self):
        # To be Overwritten by children
        raise NotImplementedError


class Header(Element):
    def __init__(self, content, params, head=1):
        super().__init__(content, params)
        self.head = head

    def to_html(self):
        return f"<h{self.head} {self.params}>{self.content}</h{self.head}>"



class Paragraph(Element):
    def to_html(self):
        return f"<p {self.params}>{self.content}</p>"


class Link(Element):
    def to_html(self):
        return f"<a href='{self.link}' {self.params}>{self.params}</a>"


class Sym(Element):
    def __init__(self, content, params=None):
        super().__init__(content, params)
        self.content = self.parse_text(content)

    def parse_text(self, contents):
        print(contents)
        if contents.strip().lower() in ['realsr', 'reals'] or contents.strip() == 'R':
            contents = "<mi>&#x211D;</mi>"
        elif contents.strip().lower() in ['integers', 'integerz', 'intz'] or contents.strip() == 'Z':
            contents = "<mi>&Zopf;</mi>"

        return contents
    
    def to_html(self):
        return f"{self.content}"

class Math(Element):
    def __init__(self, content, params=None):
        super().__init__(content, params)
        self.content = self.parse_text(content)

    def parse_text(self, contents):
        contents = contents.replace('{', '', 1)
        i = contents.rfind('}')
        if i != -1:
            contents = contents[:i] + contents[i+1:]
        while "\\sym" in contents:

            sym_params = None
            end_params = 0
            start_idx = contents.find("\\sym")
            if start_idx + 4 < len(contents) and contents[start_idx+4] == '[': # We have parameters
                end_params = contents.find(']')
                if end_params != -1:
                    sym_params = contents[contents[contents.find("\\sym")] : end_params]
                else: 
                    sym_params = ""


            sym_start = contents.find('{', start_idx)    
            sym_end = contents.find('}', start_idx)
            sym_content = contents[sym_start+1:sym_end]
            symbol = Sym(params=sym_params, content=sym_content)

            contents = contents.replace( contents[start_idx:sym_end+1], symbol.to_html(),1 )
        return contents
    def to_html(self):
        return f"<math xmlns='http://www.w3.org/1998/Math/MathML' {self.params}>{self.content}</math>"
    

class StartList(Element):
    def __init__(self, content, params=None):
        self.params = self.parse_params(params)
    

    def parse_params(self, params):
        param_classes = ['center', 'right', 'left', 'bullet', 'dash', 'starred', 'square']
        elClasses= []
        elStyles = []
        if params == None:
            return ""
        params_list = params.split(',')

        for param in params_list:
            if param.strip() in param_classes:
                elClasses.append(param.strip())

        for param in params_list:
            if param.strip().startswith('colour='):
                elStyles.append(f"color:{param.split('=')[1]};")


        formatted_params = "class='"

        for i in elClasses:
            formatted_params += f"{i} "
        
        formatted_params += "' style='"

        for i in elStyles:
            formatted_params += f"{i}"

        formatted_params += "'"
        
        return formatted_params


    def to_html(self):
        return f"<ol {self.params}>"

class EndList(Element):
    def to_html(self):
        return "</ol>"

class Item(Element):
    def to_html(self):
        return f"<li {self.params}>{self.content}</li>"

# End of text elements



def image():
    return

def pagebreak():
    return

def fontsize():
    return

def indent():
    return

def numbered():
    return

def codeblock():
    return

def checkbox():
    return

def section():
    return