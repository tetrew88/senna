"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorActivated
    target = UserMonitorTarget()
