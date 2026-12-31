"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorComparisonEvents.scenarioMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ScenarioMonitorDiffChecked
    target = ScenarioMonitorTarget()
    mothers = (MonitorDiffChecked, ScenarioMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioMonitorComparisonEvent",
        "event": "scenario monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor diff checked event"
    }
