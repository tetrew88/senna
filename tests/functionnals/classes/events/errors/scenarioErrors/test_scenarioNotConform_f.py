"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioNotConform
    target = ScenarioTarget()
