"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientEqualityChecked
    target = NetworkClientTarget()
