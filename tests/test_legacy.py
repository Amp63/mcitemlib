from mcitemlib.itemlib import Item


def test_enchantments():
    item = Item.from_snbt('{Count:1b,id:"minecraft:stone",tag:{Enchantments:[{id:"minecraft:lure",lvl:2s}]}}')
    assert item.get_enchantments() == {'minecraft:lure': 2}


def test_stored_enchantments():
    item = Item.from_snbt('{Count:1b,id:"minecraft:enchanted_book",tag:{StoredEnchantments:[{id:"minecraft:mending",lvl:1s}]}}')
    stored = item.get_component('minecraft:stored_enchantments')
    assert 'minecraft:mending' in stored
    assert int(stored['minecraft:mending']) == 1


def test_written_book_without_optional_keys():
    item = Item.from_snbt("""{Count:1b,id:"minecraft:written_book",tag:{author:"Amp__",title:"Guide",pages:['"page 1"','"page 2"']}}""")
    assert [page.to_string() for page in item.get_book_text()] == ['page 1', 'page 2']
    assert item.get_book_author() == 'Amp__'
    assert item.get_book_title().to_string() == 'Guide'
    content = item.get_component('minecraft:written_book_content')
    assert 'resolved' not in content
    assert 'generation' not in content


def test_written_book_with_optional_keys():
    item = Item.from_snbt("""{Count:1b,id:"minecraft:written_book",tag:{author:"Amp__",title:"Guide",resolved:1b,generation:2,pages:['"page 1"']}}""")
    content = item.get_component('minecraft:written_book_content')
    assert int(content['resolved']) == 1
    assert int(content['generation']) == 2


def test_writable_book():
    item = Item.from_snbt('{Count:1b,id:"minecraft:writable_book",tag:{pages:["page 1","page 2"]}}')
    assert [page.to_string() for page in item.get_book_text()] == ['page 1', 'page 2']
    assert 'minecraft:written_book_content' not in item.nbt['components']
