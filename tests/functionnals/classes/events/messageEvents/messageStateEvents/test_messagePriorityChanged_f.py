"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messagePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_messagePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessagePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessagePriorityChanged
    target = MessageTarget()
