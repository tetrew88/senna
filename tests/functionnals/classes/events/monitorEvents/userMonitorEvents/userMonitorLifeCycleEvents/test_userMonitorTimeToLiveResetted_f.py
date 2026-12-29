"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorTimeToLiveResetted
    target = UserMonitorTarget()
