"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientComparisonEvent
    target = NetworkClientTarget()
