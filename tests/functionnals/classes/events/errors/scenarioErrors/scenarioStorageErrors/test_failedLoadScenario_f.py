"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedLoadScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadScenario
    target = ScenarioTarget()
