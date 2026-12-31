"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioAttributeNotConform
    target = ScenarioTarget()
