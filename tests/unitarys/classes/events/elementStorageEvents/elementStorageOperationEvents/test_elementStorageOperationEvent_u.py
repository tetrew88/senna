"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageOperationEvents.elementStorageOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageOperationEvent
    target = ElementStorageTarget()
    mothers = (ElementStorageEvent,)
    defaultValues = {
        "elementStorageAction": "",
        "eventType": "elementStorageOperationEvent",
        "event": "element storage operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage operation event",
        "classDescription": "class contained all basic information/functinality of all element storage operation event of the core"
    }