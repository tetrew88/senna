"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioStorageEvent
    target = ScenarioTarget()
    mothers = (ClassStorageEvent, ScenarioEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "scenarioStorageEvent",
        "event": "scenario storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario storage event",
        "classDescription": "class contained all basic information/functinality of a scenario storage event"
    }
