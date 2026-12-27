"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageLockedError
    target = MessageTarget()
