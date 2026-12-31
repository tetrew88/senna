"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionTimeToLiveResetted
    target = ScenarioActionTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ScenarioActionTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioActionLifeCycleEvent",
        "event": "scenario action time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a scenario action time to live resetted event"
    }
