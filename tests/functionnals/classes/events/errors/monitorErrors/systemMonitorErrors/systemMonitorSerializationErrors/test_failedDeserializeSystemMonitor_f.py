"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorSerializationErrors.failedDeserializeSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSystemMonitor
    target = SystemMonitorTarget()
