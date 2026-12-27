"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageStateError
    target = MessageTarget()
