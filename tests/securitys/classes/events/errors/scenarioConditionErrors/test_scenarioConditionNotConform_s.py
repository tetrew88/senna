"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionNotConform
    target = ScenarioConditionTarget()
