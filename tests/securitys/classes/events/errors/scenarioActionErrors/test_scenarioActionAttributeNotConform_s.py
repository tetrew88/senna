"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionAttributeNotConform
    target = ScenarioActionTarget()
