"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.failedSerializeMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeMessage
    target = MessageTarget()
