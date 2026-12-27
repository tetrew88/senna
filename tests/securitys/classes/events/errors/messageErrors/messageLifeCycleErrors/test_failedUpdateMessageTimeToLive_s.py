"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedUpdateMessageTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMessageTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMessageTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMessageTimeToLive
    target = MessageTarget()
