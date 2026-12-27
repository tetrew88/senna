"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostEqualityChecked
    target = HostTarget()
