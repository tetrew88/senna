"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionTimeToLiveUpdated
    target = ScenarioConditionTarget()
