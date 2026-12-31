"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerPriorityChanged
    target = ElementManagerTarget()
    mothers = (ElementManagerStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "elementManagerStateEvent",
        "event": "element manager priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager priority changed event",
        "classDescription": "class contained all basic information/functinality of an element manager priority changed event"
    }