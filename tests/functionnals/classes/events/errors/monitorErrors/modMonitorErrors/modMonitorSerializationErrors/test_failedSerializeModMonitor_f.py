"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.failedSerializeModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeModMonitor
    target = ModMonitorTarget()
