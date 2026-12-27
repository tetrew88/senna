"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedResetClassTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetClassTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetClassTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetClassTimeToLive
    target = MainClassTarget()
