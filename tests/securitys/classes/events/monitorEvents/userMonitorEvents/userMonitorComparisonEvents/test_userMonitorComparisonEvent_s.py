"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorComparisonEvent
    target = UserMonitorTarget()
