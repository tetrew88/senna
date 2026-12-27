"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedResetToolTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetToolTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetToolTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetToolTimeToLive
    target = ToolTarget()
