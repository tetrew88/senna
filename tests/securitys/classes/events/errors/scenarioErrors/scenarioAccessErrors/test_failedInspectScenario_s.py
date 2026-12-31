"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.failedInspectScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectScenario
    target = ScenarioTarget()
