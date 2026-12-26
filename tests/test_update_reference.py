import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from update_reference import read_page  # noqa: E402

PAGE = """
<table><tr><td class='name'><a href='#thing'>thing</a></td>
<td class='brief'><span class='beta-icon'>BETA</span> Get a thing.</td></tr></table>
<h3 id='thing'> services/things/thing <a href="#thing">¶</a></h3>
<table class='method deprecated' cellspacing='1px'>
<tr><td class='precaption'>
<td>Consumer: <span class='required'>required</span> <span class='red'>(administrative)</span></td>
<td>Token: <span class='optional'>optional</span></td>
<td>Scopes: <span class='required'>studies</span> <span class='optional'>grades</span></td>
<td>SSL: not required</td></td></tr>
<tr><td class='caption' colspan='3'></td></tr>
<tr><td class='description' colspan='3'>
<p>Suggested replacement: <a href='#thing2'>services/things/thing2</a></p></td></tr>
<tbody class='details'>
<tr><td class='argname'>lang</td><td class='optional'>optional</td>
<td class='argdesc'><p>Default value: <b>a&amp;b</b></p><p>A code.</p></td></tr>
<tr><td class='argname'>format</td><td class='optional'>optional</td><td class='argdesc'></td></tr>
<tr><td colspan='3' class='returns'><p><b>Returned&nbsp;value:</b></p>
<p>Available fields:</p>
<ul><li><p>Primary:</p><ul>
<li ><p><b>id</b> - ID of the thing;</p><p>One of:</p><ul><li><b>a</b> - first</li></ul></li>
<li class='deprecated'><p><b>name</b> - a LangDict object.</p></li></ul></li>
<li><p>Secondary:</p><ul>
<li ><p><b>owner</b> - the owner.</p><p>This field references objects returned by
<a href='#person'>person</a> method. See its <b>returns</b> section for possible subfields.</p></li>
</ul></li></ul></td></tr>
</tbody></table>
"""


def test_page_of_the_documentation_is_read():
    assert read_page(PAGE) == {
        "services/things/thing": {
            "brief": "Get a thing.",
            "beta": False,
            "deprecated": {"by": "services/things/thing2"},
            "administrative_only": True,
            "consumer": "required",
            "token": "optional",
            "scopes": ["grades", "studies"],
            "arguments": {
                "lang": {"required": False, "default": "a&b", "text": "A code."}
            },
            "fields": {
                "id": {"text": "ID of the thing\nOne of:\n- a - first"},
                "name": {"text": "a LangDict object"},
                "owner": {
                    "secondary": True,
                    "text": "the owner",
                    "object": "services/things/person",
                },
            },
        }
    }
