"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerComparisonEvents.networkServerEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerEqualityChecked
    target = NetworkServerTarget()
