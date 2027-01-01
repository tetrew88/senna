"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorUnlocked
    target = MeasureMonitorTarget()
    mothers = (MonitorUnlocked, MeasureMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a measure monitor unlocked event"
    }