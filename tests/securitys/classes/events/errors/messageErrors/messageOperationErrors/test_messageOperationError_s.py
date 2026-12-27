"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageOperationError
    target = MessageTarget()
