"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorStorageEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorStorageEvent, ScenarioMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "scenarioMonitorStorageEvent",
        "event": "scenario monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor storage event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor storage event"
    }
