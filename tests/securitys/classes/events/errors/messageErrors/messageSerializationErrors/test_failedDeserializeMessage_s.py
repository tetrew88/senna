"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.failedDeserializeMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeMessage
    target = MessageTarget()
