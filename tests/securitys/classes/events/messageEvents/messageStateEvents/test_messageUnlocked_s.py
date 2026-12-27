"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageUnlocked
    target = MessageTarget()
