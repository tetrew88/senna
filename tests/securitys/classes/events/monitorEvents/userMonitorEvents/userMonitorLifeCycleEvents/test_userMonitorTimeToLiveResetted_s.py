"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorTimeToLiveResetted
    target = UserMonitorTarget()
