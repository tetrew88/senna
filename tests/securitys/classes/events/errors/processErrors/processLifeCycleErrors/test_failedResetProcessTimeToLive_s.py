"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedResetProcessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProcessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProcessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProcessTimeToLive
    target = ProcessTarget()
