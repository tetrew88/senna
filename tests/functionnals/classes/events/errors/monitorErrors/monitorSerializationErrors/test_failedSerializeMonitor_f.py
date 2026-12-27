"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.failedSerializeMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeMonitor
    target = MonitorTarget()
