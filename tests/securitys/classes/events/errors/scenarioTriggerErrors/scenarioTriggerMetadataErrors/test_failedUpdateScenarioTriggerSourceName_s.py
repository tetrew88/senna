"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTriggerSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTriggerSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTriggerSourceName
    target = ScenarioTriggerTarget()
