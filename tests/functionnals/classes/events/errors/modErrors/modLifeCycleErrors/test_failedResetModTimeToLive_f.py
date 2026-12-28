"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedResetModTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetModTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetModTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetModTimeToLive
    target = ModTarget()
