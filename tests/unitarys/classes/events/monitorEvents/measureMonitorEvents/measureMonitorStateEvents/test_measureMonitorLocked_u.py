"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorLocked
    target = MeasureMonitorTarget()
    mothers = (MonitorLocked, MeasureMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor locked event",
        "classDescription": "class contained all basic information/functinality of a measure monitor locked event"
    }