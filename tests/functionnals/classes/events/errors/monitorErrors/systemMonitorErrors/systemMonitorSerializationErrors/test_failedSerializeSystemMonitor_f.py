"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.failedSerializeSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeSystemMonitor
    target = SystemMonitorTarget()
