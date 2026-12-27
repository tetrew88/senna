"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedResetToolTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetToolTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetToolTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetToolTimeToLive
    target = ToolTarget()
