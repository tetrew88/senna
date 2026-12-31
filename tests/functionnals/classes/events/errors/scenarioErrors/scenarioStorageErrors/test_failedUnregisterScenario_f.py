"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.failedUnregisterScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterScenario
    target = ScenarioTarget()
