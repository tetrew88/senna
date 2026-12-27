"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.messageSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageSerializationError
    target = MessageTarget()
