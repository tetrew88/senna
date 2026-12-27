"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageEqualityChecked
    target = MessageTarget()
