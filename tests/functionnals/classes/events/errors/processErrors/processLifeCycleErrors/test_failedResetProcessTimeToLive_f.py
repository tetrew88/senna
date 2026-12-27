"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedResetProcessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProcessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProcessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProcessTimeToLive
    target = ProcessTarget()
