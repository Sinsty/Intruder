from groups import IPayload


def construct(template, payload: IPayload):
    for p in payload.generatePayload():
        template.format(*p)

