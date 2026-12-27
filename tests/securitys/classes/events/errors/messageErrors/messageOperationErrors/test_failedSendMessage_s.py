"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedSendMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSendMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSendMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSendMessage
    target = MessageTarget()
