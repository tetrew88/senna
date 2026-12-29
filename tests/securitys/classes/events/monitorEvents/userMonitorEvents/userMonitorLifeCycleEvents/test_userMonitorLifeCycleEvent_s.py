"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorLifeCycleEvent
    target = UserMonitorTarget()
