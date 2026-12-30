"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageInspected
    target = ElementStorageTarget()
    mothers = (ElementStorageAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "elementStorageAccessEvent",
        "event": "element storage inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage inspected event",
        "classDescription": "class contained all basic information/functinality of an element storage inspected event"
    }