"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.failedSerializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
