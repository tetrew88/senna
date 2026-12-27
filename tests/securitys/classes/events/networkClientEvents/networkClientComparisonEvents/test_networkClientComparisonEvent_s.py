"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientComparisonEvent
    target = NetworkClientTarget()
