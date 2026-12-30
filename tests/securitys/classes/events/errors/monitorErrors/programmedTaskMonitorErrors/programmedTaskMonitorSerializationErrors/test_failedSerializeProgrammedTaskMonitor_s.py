"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.failedSerializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
