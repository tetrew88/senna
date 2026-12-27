"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageComparisonEvent
    target = MessageTarget()
