"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import re
import sys


PRODUCT_LINE = re.compile(r"([A-Za-z0-9]{4,10})\s+[xX]([0-9]+)")


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    line = text.strip()
    match = PRODUCT_LINE.fullmatch(line)
    if match is not None:
        sku, digits = match.groups()
        digits = digits.lstrip("0")
        if 1 <= len(digits) <= 2:
            quantity = int(digits)
            if quantity <= 50:
                return sku.upper(), quantity
    raise ValueError(f"Dòng sản phẩm sai dạng: {line}")


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, quantity = parse_line(text)
    new_quantity = _merged_quantity(sku, cart.get(sku, 0), quantity)
    cart[sku] = new_quantity
    return sku, new_quantity


def _merged_quantity(sku, current_quantity, added_quantity):
    new_quantity = current_quantity + added_quantity
    if new_quantity > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
    return new_quantity


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    lines = pasted.split(";")
    pending = {}
    # Kiểm tra cả các SKU lặp trong lô trước khi cập nhật giỏ.
    for line in lines:
        sku, quantity = parse_line(line)
        current_quantity = pending.get(sku, cart.get(sku, 0))
        pending[sku] = _merged_quantity(sku, current_quantity, quantity)
    cart.update(pending)
    return len(lines)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    rows = []
    for n in sizes:
        skus = [f"HS{i:06d}" for i in range(n)]
        sku_set = set(skus)
        sku_dict = dict.fromkeys(skus, 1)
        rows.append((n, sys.getsizeof(skus), sys.getsizeof(sku_set), sys.getsizeof(sku_dict)))
    return rows
