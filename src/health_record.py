from typing import Optional

class HealthMetricNode:
    def __init__(self, value: int):
        self.value = value
        self.next: Optional["HealthMetricNode"] = None

    def __repr__(self) -> str:
        return f"HealthMetricNode({self.value})"
    
def isHealthRecordSymmetric(head: Optional[HealthMetricNode]) -> bool:
    values = []
    current = head
    while current:
        values.append(current.value)
        current = current.next
    return values == values[::-1]

def build_list(values: list) -> Optional[HealthMetricNode]:
    if not values:
        return None
    head = HealthMetricNode(values[0])
    current = head
    for v in values[1:]:
        current.next = HealthMetricNode(v)
        current = current.next
    return head
 
 
def to_list(head: Optional[HealthMetricNode]) -> list:
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result