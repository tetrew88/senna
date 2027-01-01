"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorModificationDenied
    target = MeasureMonitorTarget()
    mothers = (MonitorModificationDenied, MeasureMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of measure monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a measure monitor modification denied event"
    }