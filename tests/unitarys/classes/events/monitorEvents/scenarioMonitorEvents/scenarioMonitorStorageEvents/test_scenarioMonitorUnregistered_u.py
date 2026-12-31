"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorUnregistered
    target = ScenarioMonitorTarget()
    mothers = (MonitorUnregistered, ScenarioMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "scenarioMonitorStorageEvent",
        "event": "scenario monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor unregistered event"
    }
