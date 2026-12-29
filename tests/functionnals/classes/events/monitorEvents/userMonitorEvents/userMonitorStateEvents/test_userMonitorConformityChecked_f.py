"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorConformityChecked
    target = UserMonitorTarget()
