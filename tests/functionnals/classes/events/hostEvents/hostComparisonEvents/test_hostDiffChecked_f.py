"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostDiffChecked
    target = HostTarget()
