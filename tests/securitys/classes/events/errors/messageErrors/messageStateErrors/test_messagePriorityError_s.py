"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messagePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messagePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessagePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessagePriorityError
    target = MessageTarget()
