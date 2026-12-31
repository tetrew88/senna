"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTriggerDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTriggerDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTriggerDescription
    target = ScenarioTriggerTarget()
