"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorLoaded
    target = UserMonitorTarget()
