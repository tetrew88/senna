"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionNotConform
    target = ScenarioActionTarget()
