"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedResetMessageTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetMessageTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetMessageTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetMessageTimeToLive
    target = MessageTarget()
