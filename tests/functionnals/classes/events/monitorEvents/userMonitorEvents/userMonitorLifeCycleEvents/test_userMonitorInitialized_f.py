"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorInitialized
    target = UserMonitorTarget()
