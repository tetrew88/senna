"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedLockMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockMessage
    target = MessageTarget()
