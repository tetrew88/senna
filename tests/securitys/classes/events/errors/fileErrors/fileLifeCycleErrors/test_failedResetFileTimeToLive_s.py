"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedResetFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetFileTimeToLive
    target = FileTarget()
