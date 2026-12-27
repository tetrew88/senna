"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedReceiveMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedReceiveMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedReceiveMessage
    target = MessageTarget()
