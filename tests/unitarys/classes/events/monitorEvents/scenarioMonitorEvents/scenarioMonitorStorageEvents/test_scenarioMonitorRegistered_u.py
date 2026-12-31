"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorRegistered
    target = ScenarioMonitorTarget()
    mothers = (MonitorRegistered, ScenarioMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "scenarioMonitorStorageEvent",
        "event": "scenario monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor registered event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor registered event"
    }
