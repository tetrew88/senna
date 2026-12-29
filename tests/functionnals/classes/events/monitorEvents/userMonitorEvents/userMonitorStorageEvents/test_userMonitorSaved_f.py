"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorSaved
    target = UserMonitorTarget()
