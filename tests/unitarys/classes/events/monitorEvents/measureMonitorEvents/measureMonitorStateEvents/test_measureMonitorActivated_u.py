"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorActivated
    target = MeasureMonitorTarget()
    mothers = (MonitorActivated, MeasureMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor activated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor activated event"
    }