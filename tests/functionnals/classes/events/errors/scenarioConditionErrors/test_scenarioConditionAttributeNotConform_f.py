"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionAttributeNotConform
    target = ScenarioConditionTarget()
