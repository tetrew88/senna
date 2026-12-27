"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedSendMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSendMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSendMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSendMessage
    target = MessageTarget()
