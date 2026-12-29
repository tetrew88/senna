"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorInitialized
    target = UserMonitorTarget()
