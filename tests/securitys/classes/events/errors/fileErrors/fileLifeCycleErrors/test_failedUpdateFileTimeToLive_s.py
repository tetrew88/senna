"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedUpdateFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFileTimeToLive
    target = FileTarget()
