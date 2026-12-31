"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionNotConform
    target = ScenarioActionTarget()
