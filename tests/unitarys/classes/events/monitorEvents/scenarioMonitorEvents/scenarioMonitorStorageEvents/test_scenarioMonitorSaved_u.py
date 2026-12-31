"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorSaved
    target = ScenarioMonitorTarget()
    mothers = (MonitorSaved, ScenarioMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "scenarioMonitorStorageEvent",
        "event": "scenario monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor saved event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor saved event"
    }
