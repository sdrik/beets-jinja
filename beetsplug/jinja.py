import os

from beets.plugins import BeetsPlugin
from beets import ui
from jinja2 import Environment, FileSystemLoader, select_autoescape


class TemplatePlugin(BeetsPlugin):

    def __init__(self):
        super().__init__()
        self.config.add({
            'search_path': [],
            'outputs': [],
        })

    def _generate(self, lib, opts, args):
        query = ui.decargs(args)

        outputs = self.config['outputs'].get(list)
        if not outputs:
            # Nothing configured to generate: no-op, no error.
            return

        search_path = self.config['search_path'].get()
        loader = FileSystemLoader(search_path) if search_path else None
        env = Environment(loader=loader, autoescape=select_autoescape())

        # Compile each output's template once, up front.
        for output in outputs:
            if 'template_path' in output:
                with open(output['template_path']) as f:
                    source = f.read()
            elif 'template' in output:
                source = output['template']
            else:
                raise ui.UserError(
                    "jinja: each output needs 'template' or 'template_path'"
                )
            output['compiled'] = env.from_string(source)

        for album in lib.albums(query):
            album_dir = album.item_dir()
            context = {k: album[k] for k in album.keys(True)}
            context['items'] = list(album.items())
            for output in outputs:
                filename = album.evaluate_template(output['filename'],
                                                   for_path=True)
                dest = os.path.join(album_dir, os.fsencode(filename))
                with open(dest, 'w') as f:
                    f.write(output['compiled'].render(context))

    def commands(self):
        cmd = ui.Subcommand(
            'jinja',
            help='generate files from jinja templates using album data',
        )
        cmd.func = self._generate
        return [cmd]
