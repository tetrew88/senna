"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerLocked
    target = ElementManagerTarget()
    mothers = (ElementManagerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateEvent",
        "event": "element manager locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager locked event",
        "classDescription": "class contained all basic information/functinality of an element manager locked event"
    }