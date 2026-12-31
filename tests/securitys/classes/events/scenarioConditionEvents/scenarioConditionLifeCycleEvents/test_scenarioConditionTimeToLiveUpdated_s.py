"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionTimeToLiveUpdated
    target = ScenarioConditionTarget()
