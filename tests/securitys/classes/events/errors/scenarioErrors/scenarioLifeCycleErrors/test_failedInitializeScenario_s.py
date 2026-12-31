"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedInitializeScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeScenario
    target = ScenarioTarget()
