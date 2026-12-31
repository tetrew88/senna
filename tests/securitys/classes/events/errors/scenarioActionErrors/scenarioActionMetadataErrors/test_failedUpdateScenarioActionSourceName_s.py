"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioActionSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioActionSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioActionSourceName
    target = ScenarioActionTarget()
