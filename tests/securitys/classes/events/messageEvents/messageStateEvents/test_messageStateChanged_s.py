"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageStateChanged
    target = MessageTarget()
