"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageStateError
    target = MessageTarget()
