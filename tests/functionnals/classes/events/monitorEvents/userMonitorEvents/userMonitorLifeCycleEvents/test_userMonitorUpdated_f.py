"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorUpdated
    target = UserMonitorTarget()
