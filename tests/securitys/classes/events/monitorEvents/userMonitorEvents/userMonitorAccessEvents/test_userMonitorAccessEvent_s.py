"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorAccessEvent
    target = UserMonitorTarget()
