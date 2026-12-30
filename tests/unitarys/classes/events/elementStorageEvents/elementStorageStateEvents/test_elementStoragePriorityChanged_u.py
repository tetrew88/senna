"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStoragePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStoragePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStoragePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStoragePriorityChanged
    target = ElementStorageTarget()
    mothers = (ElementStorageStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "elementStorageStateEvent",
        "event": "element storage priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage priority changed event",
        "classDescription": "class contained all basic information/functinality of an element storage priority changed event"
    }