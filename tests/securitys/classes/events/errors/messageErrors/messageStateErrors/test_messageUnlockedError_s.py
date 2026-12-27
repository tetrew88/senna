"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.messageUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageUnlockedError
    target = MessageTarget()
