"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioAttributeNotConform
    target = ScenarioTarget()
