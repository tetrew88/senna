"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.userMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorTagsError
    target = UserMonitorTarget()
