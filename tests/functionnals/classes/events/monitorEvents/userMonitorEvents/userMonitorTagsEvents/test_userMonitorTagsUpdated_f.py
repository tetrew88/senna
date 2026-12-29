"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorTagsUpdated
    target = UserMonitorTarget()
