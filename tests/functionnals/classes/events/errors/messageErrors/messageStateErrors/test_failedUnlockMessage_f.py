"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedUnlockMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockMessage
    target = MessageTarget()
