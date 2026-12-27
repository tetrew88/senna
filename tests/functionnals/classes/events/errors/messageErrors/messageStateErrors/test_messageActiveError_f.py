"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageActiveError
    target = MessageTarget()
