"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageStateChanged
    target = ElementStorageTarget()
    mothers = (ElementStorageStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementStorageStateEvent",
        "event": "element storage state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage state changed event",
        "classDescription": "class contained all basic information/functinality of an element storage state changed event"
    }