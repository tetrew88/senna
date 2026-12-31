"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioUpdated
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario updated event",
        "classDescription": "class contained all basic information/functinality of a scenario updated event"
    }
