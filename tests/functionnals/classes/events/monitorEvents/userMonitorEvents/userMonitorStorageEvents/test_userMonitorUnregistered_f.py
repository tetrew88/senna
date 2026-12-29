"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorUnregistered
    target = UserMonitorTarget()
