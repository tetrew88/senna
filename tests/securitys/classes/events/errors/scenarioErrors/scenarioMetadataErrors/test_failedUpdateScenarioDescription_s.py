"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioDescription
    target = ScenarioTarget()
