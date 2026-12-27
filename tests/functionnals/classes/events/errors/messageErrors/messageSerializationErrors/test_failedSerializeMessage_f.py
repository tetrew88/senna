"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.failedSerializeMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeMessage
    target = MessageTarget()
