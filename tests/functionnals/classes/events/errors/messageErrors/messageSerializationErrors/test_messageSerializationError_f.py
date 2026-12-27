"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.messageSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSerializationError
    target = MessageTarget()
