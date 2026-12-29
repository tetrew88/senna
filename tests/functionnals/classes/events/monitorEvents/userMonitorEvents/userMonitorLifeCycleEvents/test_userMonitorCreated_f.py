"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorCreated
    target = UserMonitorTarget()
