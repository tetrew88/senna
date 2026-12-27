"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReceiveMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReceiveMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReceiveMessage
    target = MessageTarget()
