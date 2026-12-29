"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorComparisonEvent
    target = UserMonitorTarget()
