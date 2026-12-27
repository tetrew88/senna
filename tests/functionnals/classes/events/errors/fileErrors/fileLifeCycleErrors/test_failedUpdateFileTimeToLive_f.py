"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedUpdateFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFileTimeToLive
    target = FileTarget()
