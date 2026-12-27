"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageOperationError
    target = MessageTarget()
