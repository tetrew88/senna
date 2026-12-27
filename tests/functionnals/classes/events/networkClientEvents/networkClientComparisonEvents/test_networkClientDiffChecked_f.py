"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientComparisonEvents.networkClientDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientDiffChecked
    target = NetworkClientTarget()
