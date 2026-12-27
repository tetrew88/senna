"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMonitorIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMonitorIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMonitorIdentity
    target = MonitorTarget()
