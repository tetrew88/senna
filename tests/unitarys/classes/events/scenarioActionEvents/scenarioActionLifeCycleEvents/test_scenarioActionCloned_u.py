"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionCloned import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioActionCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ScenarioActionCloned
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action cloned event",
        "classDescription": "class contained all basic information/functinality of a scenario action cloned event"
    }
