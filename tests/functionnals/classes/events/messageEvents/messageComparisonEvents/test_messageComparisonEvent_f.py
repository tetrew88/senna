"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageComparisonEvent
    target = MessageTarget()
