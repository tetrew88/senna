"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedAddSystemMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSystemMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSystemMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSystemMonitorTag
    target = SystemMonitorTarget()
