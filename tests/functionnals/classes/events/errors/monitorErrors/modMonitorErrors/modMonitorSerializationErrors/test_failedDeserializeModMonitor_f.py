"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.failedDeserializeModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeModMonitor
    target = ModMonitorTarget()
