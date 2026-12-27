"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerComparisonEvent
    target = NetworkServerTarget()
