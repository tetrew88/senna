"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionCloned import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioConditionCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ScenarioConditionCloned
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition cloned event",
        "classDescription": "class contained all basic information/functinality of a scenario condition cloned event"
    }
