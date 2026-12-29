"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorAccessEvents.userMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorChecksumVerified
    target = UserMonitorTarget()
