"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorChecksumVerified
    target = UserMonitorTarget()
