"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedSaveScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveScenario
    target = ScenarioTarget()
