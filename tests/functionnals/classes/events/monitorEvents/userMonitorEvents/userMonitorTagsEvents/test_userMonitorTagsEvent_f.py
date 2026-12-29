"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorTagsEvent
    target = UserMonitorTarget()
