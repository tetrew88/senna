"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostEqualityChecked
    target = HostTarget()
