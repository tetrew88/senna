"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTriggerExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTriggerExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTriggerExtraData
    target = ScenarioTriggerTarget()
