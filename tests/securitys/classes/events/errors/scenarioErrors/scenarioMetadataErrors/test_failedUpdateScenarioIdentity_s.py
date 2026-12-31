"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioIdentity
    target = ScenarioTarget()
