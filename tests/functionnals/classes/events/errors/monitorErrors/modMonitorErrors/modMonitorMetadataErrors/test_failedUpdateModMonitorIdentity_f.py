"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModMonitorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModMonitorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModMonitorIdentity
    target = ModMonitorTarget()
