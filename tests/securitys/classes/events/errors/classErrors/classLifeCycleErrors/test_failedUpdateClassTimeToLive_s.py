"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClassTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateClassTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateClassTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateClassTimeToLive
    target = MainClassTarget()
