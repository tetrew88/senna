"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioTriggerSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioTriggerSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioTriggerSourceName
    target = ScenarioTriggerTarget()
