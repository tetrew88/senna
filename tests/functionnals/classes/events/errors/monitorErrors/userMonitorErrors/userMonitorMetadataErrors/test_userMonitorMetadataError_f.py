"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.userMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorMetadataError
    target = UserMonitorTarget()
