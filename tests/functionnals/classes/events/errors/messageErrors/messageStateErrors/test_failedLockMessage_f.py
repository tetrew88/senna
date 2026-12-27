"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedLockMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockMessage
    target = MessageTarget()
