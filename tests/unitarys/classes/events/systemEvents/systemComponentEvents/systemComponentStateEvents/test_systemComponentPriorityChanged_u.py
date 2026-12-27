"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentPriorityChanged
    target = SystemComponentTarget()
    mothers = (SystemComponentStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemComponentStateEvent",
        "event": "system component priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component priority changed event",
        "classDescription": "class contained all basic information/functinality of a system component priority changed event"
    }
