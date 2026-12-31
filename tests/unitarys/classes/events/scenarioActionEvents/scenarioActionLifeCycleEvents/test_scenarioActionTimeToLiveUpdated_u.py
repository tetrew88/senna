"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionTimeToLiveUpdated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action time to live updated event",
        "classDescription": "class contained all basic information/functinality of a scenario action time to live updated event"
    }
