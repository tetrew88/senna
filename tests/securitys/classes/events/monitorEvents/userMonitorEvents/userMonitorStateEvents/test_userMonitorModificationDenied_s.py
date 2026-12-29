"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorModificationDenied
    target = UserMonitorTarget()
