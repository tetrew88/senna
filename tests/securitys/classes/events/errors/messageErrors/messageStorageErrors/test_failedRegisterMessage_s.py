"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedRegisterMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterMessage
    target = MessageTarget()
