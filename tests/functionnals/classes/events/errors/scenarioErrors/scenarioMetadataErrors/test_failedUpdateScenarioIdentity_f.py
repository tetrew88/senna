"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioIdentity
    target = ScenarioTarget()
