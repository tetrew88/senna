"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerStateEvent
    target = ElementManagerTarget()
    mothers = (ClassStateEvent, ElementManagerEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementManagerStateEvent",
        "event": "element manager state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager state event",
        "classDescription": "class contained all basic information/functinality of an element manager state event"
    }