"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorTimeToLiveUpdated
    target = UserMonitorTarget()
