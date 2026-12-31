"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionNotConform
    target = ScenarioConditionTarget()
