"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioSourceName
    target = ScenarioTarget()
