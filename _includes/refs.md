{% for t in site.data.topics %}{% for w in t[1] %}
[{{ w.id }}]: {{ w.url }}{% endfor %}{% endfor %}
