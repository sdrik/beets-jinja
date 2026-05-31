# beets-jinja

A [beets](https://beets.io/) plugin that generates files from
[Jinja2](https://jinja.palletsprojects.com/) templates using your album data —
for example per-album `.nfo`, playlist, or sidecar files written straight into
each album's directory.

Compatible with beets 2.x (tested on beets 2.11).

## Installation

From a checkout, in editable mode (development):

```sh
pip install -e .
```

Or directly from GitHub:

```sh
pip install git+https://github.com/sdrik/beets-jinja
```

Then enable the plugin in your beets configuration:

```yaml
plugins: jinja   # add `jinja` to your existing plugins list
```

## Configuration

Add a `jinja:` section to your beets config. Each entry under `outputs`
describes one file to generate per album:

```yaml
jinja:
  # Optional: directories searched by Jinja's loader, e.g. for {% include %}.
  search_path: []

  outputs:
    - filename: $albumartist - $album.nfo   # beets path template
      template: |-
        {{ album }} - {{ albumartist }}
        {% for item in items %}
        {{ item.title }}
        {% endfor %}
```

### Output options

- **`filename`** (required): a beets path template (e.g. `$albumartist - $album.nfo`)
  evaluated per album. The result is written inside that album's directory.
- **`template`**: an inline Jinja2 template string.
- **`template_path`**: path to a Jinja2 template file. Use this *or* `template`
  (one of the two is required per output).

If `outputs` is missing or empty, the command does nothing.

### Template context

Each template is rendered with:

- every album field (fixed, flexible, and computed — e.g. `album`,
  `albumartist`, `year`, …), referenced directly: `{{ album }}`.
- `items`: the list of the album's tracks. Each item exposes its fields as
  attributes: `{% for item in items %}{{ item.title }}{% endfor %}`.

## Usage

```sh
beet jinja [QUERY]
```

Runs over the albums matching `QUERY` (all albums if omitted) and writes the
configured output files into each album's directory.

## License

MIT — see [LICENSE](LICENSE).
