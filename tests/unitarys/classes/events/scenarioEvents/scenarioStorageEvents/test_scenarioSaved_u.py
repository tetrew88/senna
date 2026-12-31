"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioSaved
    target = ScenarioTarget()
    mothers = (ScenarioStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "scenarioStorageEvent",
        "event": "scenario saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario saved event",
        "classDescription": "class contained all basic information/functinality of a scenario saved event"
    }
