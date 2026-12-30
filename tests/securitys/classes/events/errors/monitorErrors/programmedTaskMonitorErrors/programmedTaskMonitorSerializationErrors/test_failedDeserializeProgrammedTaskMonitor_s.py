"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.failedDeserializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProgrammedTaskMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
