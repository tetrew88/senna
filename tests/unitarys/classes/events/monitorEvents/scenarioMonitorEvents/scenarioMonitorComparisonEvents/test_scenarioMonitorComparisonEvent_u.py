"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorComparisonEvents.scenarioMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ScenarioMonitorComparisonEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorComparisonEvent, ScenarioMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "scenarioMonitorComparisonEvent",
        "event": "scenario monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor comparison event"
    }
