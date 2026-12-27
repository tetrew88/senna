"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedSignMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSignMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSignMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSignMessage
    target = MessageTarget()
