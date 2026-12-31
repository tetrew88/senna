"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioLoaded
    target = ScenarioTarget()
    mothers = (ScenarioStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "scenarioStorageEvent",
        "event": "scenario loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario loaded event",
        "classDescription": "class contained all basic information/functinality of a scenario loaded event"
    }
