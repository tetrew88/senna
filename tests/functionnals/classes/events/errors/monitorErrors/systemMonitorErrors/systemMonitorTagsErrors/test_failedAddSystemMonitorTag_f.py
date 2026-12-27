"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedAddSystemMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSystemMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSystemMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSystemMonitorTag
    target = SystemMonitorTarget()
