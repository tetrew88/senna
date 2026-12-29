"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorUpdated
    target = UserMonitorTarget()
