"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStorageErrors.failedRegisterMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterMessage
    target = MessageTarget()
