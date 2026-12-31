"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerTimeToLiveResetted
    target = ScenarioTriggerTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ScenarioTriggerTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioTriggerLifeCycleEvent",
        "event": "scenario trigger time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger time to live resetted event"
    }
