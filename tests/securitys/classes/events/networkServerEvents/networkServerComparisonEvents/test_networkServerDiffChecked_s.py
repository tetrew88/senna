"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerDiffChecked
    target = NetworkServerTarget()
