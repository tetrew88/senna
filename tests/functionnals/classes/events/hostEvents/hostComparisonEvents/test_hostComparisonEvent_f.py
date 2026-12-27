"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostComparisonEvent
    target = HostTarget()
