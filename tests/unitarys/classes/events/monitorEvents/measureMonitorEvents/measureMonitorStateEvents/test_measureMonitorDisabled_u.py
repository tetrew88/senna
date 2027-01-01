"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorDisabled
    target = MeasureMonitorTarget()
    mothers = (MonitorDisabled, MeasureMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a measure monitor disabled event"
    }