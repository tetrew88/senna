"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorTagAdded
    target = UserMonitorTarget()
