"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ScenarioMonitorCloned
    target = ScenarioMonitorTarget()
    mothers = (MonitorCloned, ScenarioMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "scenarioMonitorLifeCycleEvent",
        "event": "scenario monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor cloned event"
    }
