"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorLifeCycleEvent
    target = UserMonitorTarget()
