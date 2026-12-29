"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorActivated
    target = UserMonitorTarget()
