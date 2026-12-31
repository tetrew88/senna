"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedUnregisterScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterScenario
    target = ScenarioTarget()
