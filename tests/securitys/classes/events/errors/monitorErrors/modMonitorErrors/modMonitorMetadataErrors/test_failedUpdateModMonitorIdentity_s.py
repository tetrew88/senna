"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModMonitorIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModMonitorIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModMonitorIdentity
    target = ModMonitorTarget()
