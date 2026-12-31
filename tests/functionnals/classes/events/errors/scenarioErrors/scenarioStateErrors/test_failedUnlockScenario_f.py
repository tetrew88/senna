"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedUnlockScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockScenario
    target = ScenarioTarget()
