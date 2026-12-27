"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.failedUpdateMessageTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMessageTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMessageTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMessageTimeToLive
    target = MessageTarget()
