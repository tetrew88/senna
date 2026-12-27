"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.failedDeserializeMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeMessage
    target = MessageTarget()
