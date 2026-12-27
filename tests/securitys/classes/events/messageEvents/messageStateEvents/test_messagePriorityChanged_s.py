"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messagePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_messagePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessagePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessagePriorityChanged
    target = MessageTarget()
