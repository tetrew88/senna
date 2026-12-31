"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionTimeToLiveResetted
    target = ScenarioConditionTarget()
