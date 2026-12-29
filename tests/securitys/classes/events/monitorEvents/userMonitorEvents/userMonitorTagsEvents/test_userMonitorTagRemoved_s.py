"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorTagRemoved
    target = UserMonitorTarget()
