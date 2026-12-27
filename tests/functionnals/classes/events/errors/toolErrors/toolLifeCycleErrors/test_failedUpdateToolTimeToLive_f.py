"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedUpdateToolTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateToolTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateToolTimeToLive
    target = ToolTarget()
