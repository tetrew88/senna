"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageLocked
    target = MessageTarget()
