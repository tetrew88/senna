"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorLoaded
    target = ScenarioMonitorTarget()
    mothers = (MonitorLoaded, ScenarioMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "scenarioMonitorStorageEvent",
        "event": "scenario monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor loaded event"
    }
