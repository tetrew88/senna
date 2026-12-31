"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerUnlocked
    target = ElementManagerTarget()
    mothers = (ElementManagerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementManagerStateEvent",
        "event": "element manager unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager unlocked event",
        "classDescription": "class contained all basic information/functinality of an element manager unlocked event"
    }