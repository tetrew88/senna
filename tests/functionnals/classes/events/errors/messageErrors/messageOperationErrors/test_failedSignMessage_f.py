"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedSignMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSignMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSignMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSignMessage
    target = MessageTarget()
