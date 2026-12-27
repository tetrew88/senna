"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassStateEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "classStateEvent",
        "event": "class state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class state event",
        "classDescription": "class contained all basic information/functinality of a class state event"
    }
