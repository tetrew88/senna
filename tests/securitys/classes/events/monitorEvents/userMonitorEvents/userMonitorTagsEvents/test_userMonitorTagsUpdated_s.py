"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorTagsUpdated
    target = UserMonitorTarget()
