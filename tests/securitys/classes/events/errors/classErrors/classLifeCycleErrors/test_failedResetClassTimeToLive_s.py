"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedResetClassTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetClassTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetClassTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetClassTimeToLive
    target = MainClassTarget()
