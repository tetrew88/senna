"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messagePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messagePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessagePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessagePriorityError
    target = MessageTarget()
