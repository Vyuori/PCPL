def field(items, *args):
    assert args, "Укажите хотя бы один ключ"
    for item in items:
        if len(args) == 1:
            value = item.get(args[0])
            if value is not None:
                yield value
        else:
            result = {k: item[k] for k in args
                      if item.get(k) is not None}
            if result:
                yield result


if __name__ == "__main__":
    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван", "color": "black"},
        {"title": None, "price": None},
    ]
    print(list(field(goods, "title")))
    print(list(field(goods, "title", "price")))
