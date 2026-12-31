"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioActionExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioActionExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioActionExtraData
    target = ScenarioActionTarget()
