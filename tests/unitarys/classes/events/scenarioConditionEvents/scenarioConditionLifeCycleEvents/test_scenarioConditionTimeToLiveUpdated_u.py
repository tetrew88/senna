"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionTimeToLiveUpdated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition time to live updated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition time to live updated event"
    }
