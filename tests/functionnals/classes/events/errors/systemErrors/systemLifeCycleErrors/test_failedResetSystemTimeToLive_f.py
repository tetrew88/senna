"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedResetSystemTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetSystemTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetSystemTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetSystemTimeToLive
    target = SystemTarget()
