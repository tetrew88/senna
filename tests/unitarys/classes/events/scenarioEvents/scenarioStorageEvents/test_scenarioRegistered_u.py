"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioRegistered
    target = ScenarioTarget()
    mothers = (ScenarioStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "scenarioStorageEvent",
        "event": "scenario registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario registered event",
        "classDescription": "class contained all basic information/functinality of a scenario registered event"
    }
