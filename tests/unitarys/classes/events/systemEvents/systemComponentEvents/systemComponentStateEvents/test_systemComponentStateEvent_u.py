"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentStateEvent
    target = SystemComponentTarget()
    mothers = (ClassStateEvent, SystemComponentEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemComponentStateEvent",
        "event": "system component state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component state event",
        "classDescription": "class contained all basic information/functinality of a system component state event"
    }
