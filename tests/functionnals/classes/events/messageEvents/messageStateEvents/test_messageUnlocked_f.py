"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageUnlocked
    target = MessageTarget()
