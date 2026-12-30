"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageStateEvent
    target = ElementStorageTarget()
    mothers = (ClassStateEvent, ElementStorageEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementStorageStateEvent",
        "event": "element storage state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage state event",
        "classDescription": "class contained all basic information/functinality of an element storage state event"
    }