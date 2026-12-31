"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.scenarioTriggerMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerMetadataError
    target = ScenarioTriggerTarget()
