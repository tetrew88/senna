"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedCloneScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneScenario
    target = ScenarioTarget()
