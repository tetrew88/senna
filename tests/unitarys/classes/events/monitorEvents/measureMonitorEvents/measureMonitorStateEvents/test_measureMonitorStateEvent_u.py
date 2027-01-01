"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorStateEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorStateEvent, MeasureMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor state event",
        "classDescription": "class contained all basic information/functinality of a measure monitor state event"
    }