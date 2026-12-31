"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionTimeToLiveResetted
    target = ScenarioConditionTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ScenarioConditionTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioConditionLifeCycleEvent",
        "event": "scenario condition time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a scenario condition time to live resetted event"
    }
