"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageLockedError
    target = MessageTarget()
