"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedDisableScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableScenario
    target = ScenarioTarget()
