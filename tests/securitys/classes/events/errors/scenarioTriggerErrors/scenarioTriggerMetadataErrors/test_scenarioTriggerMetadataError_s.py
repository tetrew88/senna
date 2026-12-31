"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.scenarioTriggerMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerMetadataError
    target = ScenarioTriggerTarget()
