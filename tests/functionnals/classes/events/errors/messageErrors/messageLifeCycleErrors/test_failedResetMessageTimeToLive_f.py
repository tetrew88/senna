"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedResetMessageTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetMessageTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetMessageTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetMessageTimeToLive
    target = MessageTarget()
