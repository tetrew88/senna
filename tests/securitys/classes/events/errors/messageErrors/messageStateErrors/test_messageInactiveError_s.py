"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageInactiveError
    target = MessageTarget()
