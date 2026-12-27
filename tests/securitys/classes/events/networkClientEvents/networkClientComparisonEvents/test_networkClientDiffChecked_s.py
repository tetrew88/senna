"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientDiffChecked
    target = NetworkClientTarget()
