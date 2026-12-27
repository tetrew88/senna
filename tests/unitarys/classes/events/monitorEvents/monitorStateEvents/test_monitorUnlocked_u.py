"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorUnlocked
    target = MonitorTarget()
    mothers = (MonitorStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "monitorStateEvent",
        "event": "monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a monitor unlocked event"
    }
