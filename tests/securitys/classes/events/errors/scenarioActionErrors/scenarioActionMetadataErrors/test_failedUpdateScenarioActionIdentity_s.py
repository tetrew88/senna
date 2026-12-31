"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioActionIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioActionIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioActionIdentity
    target = ScenarioActionTarget()
