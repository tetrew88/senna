"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionUpdated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleEvent,)
    defaultValues = {
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action updated event",
        "classDescription": "class contained all basic information/functinality of a scenario action updated event"
    }
