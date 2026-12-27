"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClassTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateClassTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateClassTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateClassTimeToLive
    target = MainClassTarget()
