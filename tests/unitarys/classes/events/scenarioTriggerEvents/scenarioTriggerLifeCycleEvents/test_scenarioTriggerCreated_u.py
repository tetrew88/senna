"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerCreated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger created event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger created event"
    }
