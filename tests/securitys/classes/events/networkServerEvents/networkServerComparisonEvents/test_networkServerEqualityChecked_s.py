"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerEqualityChecked
    target = NetworkServerTarget()
