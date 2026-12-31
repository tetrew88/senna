"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedRegisterScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterScenario
    target = ScenarioTarget()
