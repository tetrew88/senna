"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionModificationDenied
    target = ScenarioConditionTarget()
