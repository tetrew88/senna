"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.userMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorTagsError
    target = UserMonitorTarget()
