"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorComparisonEvents.scenarioMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ScenarioMonitorEqualityChecked
    target = ScenarioMonitorTarget()
    mothers = (MonitorEqualityChecked, ScenarioMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioMonitorComparisonEvent",
        "event": "scenario monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor equality checked event"
    }
