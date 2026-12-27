"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentStateChanged
    target = SystemComponentTarget()
    mothers = (SystemComponentStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemComponentStateEvent",
        "event": "system component state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component state changed event",
        "classDescription": "class contained all basic information/functinality of a system component state changed event"
    }
