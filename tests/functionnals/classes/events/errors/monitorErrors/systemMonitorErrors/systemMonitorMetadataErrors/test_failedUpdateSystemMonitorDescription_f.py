"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemMonitorDescription
    target = SystemMonitorTarget()
