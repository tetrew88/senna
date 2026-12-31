"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerStateChanged
    target = ElementManagerTarget()
    mothers = (ElementManagerStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementManagerStateEvent",
        "event": "element manager state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager state changed event",
        "classDescription": "class contained all basic information/functinality of an element manager state changed event"
    }