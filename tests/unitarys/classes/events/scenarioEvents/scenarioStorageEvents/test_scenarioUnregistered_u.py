"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioUnregistered
    target = ScenarioTarget()
    mothers = (ScenarioStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "scenarioStorageEvent",
        "event": "scenario unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario unregistered event",
        "classDescription": "class contained all basic information/functinality of a scenario unregistered event"
    }
