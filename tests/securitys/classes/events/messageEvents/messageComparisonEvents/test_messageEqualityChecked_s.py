"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageEqualityChecked
    target = MessageTarget()
