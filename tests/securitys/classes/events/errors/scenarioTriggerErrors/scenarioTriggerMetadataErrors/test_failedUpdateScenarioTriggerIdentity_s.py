"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioTriggerIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioTriggerIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioTriggerIdentity
    target = ScenarioTriggerTarget()
