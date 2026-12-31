"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerCloned import *
from tests.commons.commonOperationTests_u import *

class Test_scenarioTriggerCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ScenarioTriggerCloned
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger cloned event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger cloned event"
    }
