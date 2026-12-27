"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostComparisonEvents.hostComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostComparisonEvent
    target = HostTarget()
