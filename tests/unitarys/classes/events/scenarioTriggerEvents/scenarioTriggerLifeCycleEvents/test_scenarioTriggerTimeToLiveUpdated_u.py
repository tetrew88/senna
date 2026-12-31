"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerTimeToLiveUpdated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger time to live updated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger time to live updated event"
    }
