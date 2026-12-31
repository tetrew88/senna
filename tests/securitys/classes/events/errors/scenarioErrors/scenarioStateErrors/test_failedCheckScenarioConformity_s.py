"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedCheckScenarioConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioConformity
    target = ScenarioTarget()
