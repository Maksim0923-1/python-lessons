import random
from contextlib import redirect_stdout
from io import StringIO
from pptx import Presentation
from pptx.util import Pt

slides = Presentation()
for name in dir(random):
    if name in ('choice', 'randint', 'random', 'shuffle', 'uniform'):
        slide = slides.slides.add_slide(slides.slide_layouts[1])
        slide.shapes.title.text = 'random.' + name
        info = StringIO()
        with redirect_stdout(info):
            help(getattr(random, name))
        body = slide.placeholders[1]
        body.text = info.getvalue().strip().split('\n\n', 1)[-1]
        for paragraph in body.text_frame.paragraphs:
            paragraph.font.name = 'Courier New'
            paragraph.font.size = Pt(16)
        slide.shapes.title.text_frame.paragraphs[0].font.name = 'Courier New'
slides.save('res.pptx')
