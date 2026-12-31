"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTriggerIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTriggerIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTriggerIdentity
    target = ScenarioTriggerTarget()
