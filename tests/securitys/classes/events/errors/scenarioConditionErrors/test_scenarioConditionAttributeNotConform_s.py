"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionAttributeNotConform
    target = ScenarioConditionTarget()
