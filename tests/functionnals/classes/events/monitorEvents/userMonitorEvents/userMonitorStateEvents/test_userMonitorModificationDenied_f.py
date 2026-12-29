"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorModificationDenied
    target = UserMonitorTarget()
