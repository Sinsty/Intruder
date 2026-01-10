from groups import IPayload


def construct(template: str, payload: IPayload) -> None:
    for p in payload.generatePayload():
        print(template.format(**p))


