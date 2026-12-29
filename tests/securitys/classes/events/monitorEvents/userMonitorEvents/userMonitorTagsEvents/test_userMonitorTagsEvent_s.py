"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorTagsEvent
    target = UserMonitorTarget()
