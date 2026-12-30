"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.failedDeserializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProgrammedTaskMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
