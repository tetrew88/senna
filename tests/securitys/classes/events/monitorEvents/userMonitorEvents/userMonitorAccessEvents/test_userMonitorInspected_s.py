"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorInspected
    target = UserMonitorTarget()
