"""입고 경계와 영수증 순서로 LOT의 소비 이력을 다시 만든다. 결손은 미확인으로 남긴다."""


def trace(shop,orders,receipts,initial):
    """입고가 확인되기 전에 판매한 주문에는 새 LOT를 연결하지 않는다."""
    prefix=("B","P")[shop]
    nodes=[dict(code=prefix+"0",qty=initial,remaining=initial,after=0,orders=[],supplier="기초 재고")]
    for receipt in receipts:
        for lot in receipt["lots"]:
            nodes.append(dict(code=lot["code"],qty=lot["qty"],remaining=lot["qty"],
                              after=receipt["after"],orders=[],supplier=receipt["supplier"]))
    unknown=[]
    seen={}
    for number,grams in sorted(orders):
        if number in seen:
            if seen[number]!=grams:
                raise ValueError("영수증 충돌")
            continue
        seen[number]=grams
        for node in nodes:
            if not grams:
                break
            if number<=node["after"]:
                continue
            used=min(grams,node["remaining"])
            if used:
                node["remaining"]-=used
                node["orders"].append([number,used])
                grams-=used
        if grams:
            unknown.append([number,grams])
    return dict(lots=nodes,unknown=unknown)


def recall(report,code):
    """이력 하나를 고르고 이미 사용한 주문과 아직 남은 격리 후보량을 나눈다."""
    lot=next((item for item in report["lots"] if item["code"]==code),None)
    if not lot:
        raise ValueError("LOT 확인")
    return dict(code=code,orders=lot["orders"],hold=lot["remaining"])
