"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorCloned
    target = UserMonitorTarget()
