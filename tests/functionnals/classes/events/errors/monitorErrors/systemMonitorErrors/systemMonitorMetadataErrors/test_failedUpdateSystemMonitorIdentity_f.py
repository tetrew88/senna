"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemMonitorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemMonitorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemMonitorIdentity
    target = SystemMonitorTarget()
