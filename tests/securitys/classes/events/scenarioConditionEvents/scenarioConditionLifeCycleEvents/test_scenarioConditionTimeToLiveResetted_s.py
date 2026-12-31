"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionTimeToLiveResetted
    target = ScenarioConditionTarget()
