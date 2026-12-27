"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerDiffChecked
    target = NetworkServerTarget()
