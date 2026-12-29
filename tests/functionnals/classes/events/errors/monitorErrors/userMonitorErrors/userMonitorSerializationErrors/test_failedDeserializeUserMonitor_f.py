"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.failedDeserializeUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeUserMonitor
    target = UserMonitorTarget()
