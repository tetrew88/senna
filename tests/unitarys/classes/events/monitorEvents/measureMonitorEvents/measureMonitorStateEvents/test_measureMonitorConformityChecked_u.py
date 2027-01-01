"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorConformityChecked
    target = MeasureMonitorTarget()
    mothers = (MonitorConformityChecked, MeasureMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a measure monitor conformity checked event"
    }