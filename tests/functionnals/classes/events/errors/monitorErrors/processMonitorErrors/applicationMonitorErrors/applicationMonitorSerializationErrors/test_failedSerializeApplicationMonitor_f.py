"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.failedSerializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeApplicationMonitor
    target = ApplicationMonitorTarget()
