from htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Node must have a tag")
        if self.children is None:
            raise ValueError("Node must have a childrens")
        result_str = f"<{self.tag}>"
        for el in self.children:
            result_str += el.to_html()
        result_str += f"</{self.tag}>"
        return result_str
