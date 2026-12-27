"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedResetFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetFileTimeToLive
    target = FileTarget()
