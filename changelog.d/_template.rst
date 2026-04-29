{% for section, _ in sections.items() %}
{% set underline = "#" %}
{% if sections[section] %}
.. towncrier release notes start
{% for category, val in definitions.items() if category in sections[section] %}

{{ definitions[category]['name'] }}
{{ "-" * definitions[category]['name']|length }}

{% for text, values in sections[section][category].items() %}
- {{ text }}{% if values %} ({{ values|join(', ') }}){% endif %}

{% endfor %}
{% endfor %}
{% else %}
No significant changes.

{% endif %}
{% endfor %}
