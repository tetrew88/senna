"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTimeToLiveUpdated
    target = ScenarioTarget()
    mothers = (ScenarioLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario time to live updated event",
        "classDescription": "class contained all basic information/functinality of a scenario time to live updated event"
    }
