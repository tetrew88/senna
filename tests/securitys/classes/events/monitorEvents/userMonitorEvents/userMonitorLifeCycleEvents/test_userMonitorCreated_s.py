"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorCreated
    target = UserMonitorTarget()
