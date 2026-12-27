"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStateEvent
    target = SystemTarget()
    mothers = (ClassStateEvent, SystemEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStateEvent",
        "event": "system state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system state event",
        "classDescription": "class contained all basic information/functinality of a system state event"
    }
