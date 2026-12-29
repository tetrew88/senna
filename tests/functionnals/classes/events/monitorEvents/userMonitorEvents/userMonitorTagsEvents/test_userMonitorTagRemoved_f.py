"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorTagRemoved
    target = UserMonitorTarget()
