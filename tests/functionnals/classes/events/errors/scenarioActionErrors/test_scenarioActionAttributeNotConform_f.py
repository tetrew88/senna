"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionAttributeNotConform
    target = ScenarioActionTarget()
