"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTimeToLiveResetted
    target = ScenarioTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ScenarioTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "scenarioLifeCycleEvent",
        "event": "scenario time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a scenario time to live resetted event"
    }
