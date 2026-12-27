"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientEqualityChecked
    target = NetworkClientTarget()
