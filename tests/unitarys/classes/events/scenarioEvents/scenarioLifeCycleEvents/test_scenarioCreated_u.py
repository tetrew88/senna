"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioCreated
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario created event",
        "classDescription": "class contained all basic information/functinality of a scenario created event"
    }
