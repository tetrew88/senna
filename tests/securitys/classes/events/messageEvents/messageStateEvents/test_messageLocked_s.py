"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageLocked
    target = MessageTarget()
