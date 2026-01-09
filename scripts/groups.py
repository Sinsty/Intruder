from collections.abc import Iterator
from abc import ABC, abstractmethod
from enum import StrEnum, auto


class GroupIterationType(StrEnum):
    PARALLEL=auto()
    ALL_COMBINATIONS=auto()


class IPayload(ABC):
    @abstractmethod
    def generatePayload() -> list[dict[str, str]]:
        pass


class Payload(IPayload):
    def __init__(self, position: str, args: list[str]) -> None:
        self.position = position
        self.args = args

    def generatePayload(self) -> list[dict[str, str]]:
        final_payload=list()
        for arg in self.args:
            final_payload.append({self.position: arg})

        return final_payload



class Group(IPayload):
    def __init__(self, payloads: list[IPayload], iteration_type: GroupIterationType) -> None:
        self.payloads = payloads
        self.iteration_type=iteration_type
    
    def __generateParallelPayload(self) -> list[dict[str, str]]:
        generated_payloads = [p.generatePayload() for p in self.payloads]
        min_length_payload = min(len(p) for p in generated_payloads)
        
        final_payload = list()
        for i in range(min_length_payload):

            combined_payload = dict()
            for p in generated_payloads:
                combined_payload = combined_payload | p[i]

            final_payload.append(combined_payload)

        return final_payload
                
    
    def __getPayloadsCombinationsCount(self) -> int:
        generated_payloads = [p.generatePayload() for p in self.payloads]
        
        combinations_count = 1
        for payload in generated_payloads:
            combinations_count *= len(payload)

        return combinations_count

    def __generateALLCOMBINATIONSPayload(self) -> list[dict[str, str]]:
        generated_payloads = [p.generatePayload() for p in self.payloads]
        combinations_count = self.__getPayloadsCombinationsCount()
        
        final_payload = list()
        s = 0
        while s != combinations_count:
            k = s
            combined_payload = dict()
            for i in range(len(generated_payloads)):
                j = k%len(a[i])
                combined_payload = combined_payload | a[i][j]
                k //= len(a[i])
            
            final_payload.append(combined_payload)
            s += 1

        return final_payload

    def generatePayload(self) -> list[dict[str, str]]:
        if self.iteration_type == GroupIterationType.ALL_COMBINATIONS:
            return self.__generateParallelTypePayload()
        elif self.iteration_type == GroupIterationType.PARALLEL:
            return self.__generateParallelPayload()
        else:
            raise Exception(f"Wron group iteration type provided: {self.iteration_type}")

