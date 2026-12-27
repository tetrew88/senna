"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedUnlockMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockMessage
    target = MessageTarget()
