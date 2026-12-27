"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.failedUpdateSystemTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemTimeToLive
    target = SystemTarget()
