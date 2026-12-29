"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.failedDeserializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeApplicationMonitor
    target = ApplicationMonitorTarget()
