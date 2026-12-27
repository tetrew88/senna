"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerComparisonEvent
    target = NetworkServerTarget()
