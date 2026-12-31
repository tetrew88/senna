"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioNotConform
    target = ScenarioTarget()
