"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorTimeToLiveUpdated
    target = UserMonitorTarget()
