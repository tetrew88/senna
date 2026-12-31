"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionModificationDenied
    target = ScenarioConditionTarget()
