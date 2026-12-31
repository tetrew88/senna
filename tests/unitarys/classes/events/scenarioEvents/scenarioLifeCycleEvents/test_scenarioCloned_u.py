"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioCloned import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ScenarioCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ScenarioCloned
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario cloned event",
        "classDescription": "class contained all basic information/functinality of a scenario cloned event"
    }
