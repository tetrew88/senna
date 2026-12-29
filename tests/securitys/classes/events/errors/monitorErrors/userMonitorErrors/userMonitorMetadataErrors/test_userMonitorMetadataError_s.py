"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.userMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorMetadataError
    target = UserMonitorTarget()
