"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedUpdateToolTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateToolTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateToolTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateToolTimeToLive
    target = ToolTarget()
