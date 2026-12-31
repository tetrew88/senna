"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioAccessErrors.failedCheckScenarioChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioChecksum
    target = ScenarioTarget()
