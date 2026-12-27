"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.failedDeserializeMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeMonitor
    target = MonitorTarget()
