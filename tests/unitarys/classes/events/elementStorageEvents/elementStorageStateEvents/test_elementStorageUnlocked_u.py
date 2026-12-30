"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageUnlocked
    target = ElementStorageTarget()
    mothers = (ElementStorageStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementStorageStateEvent",
        "event": "element storage unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage unlocked event",
        "classDescription": "class contained all basic information/functinality of an element storage unlocked event"
    }