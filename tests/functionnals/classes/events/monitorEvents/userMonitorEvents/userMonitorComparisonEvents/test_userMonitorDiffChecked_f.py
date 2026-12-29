"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorComparisonEvents.userMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorDiffChecked
    target = UserMonitorTarget()
