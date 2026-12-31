"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerUpdated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger updated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger updated event"
    }
