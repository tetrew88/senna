"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedSaveScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveScenario
    target = ScenarioTarget()
