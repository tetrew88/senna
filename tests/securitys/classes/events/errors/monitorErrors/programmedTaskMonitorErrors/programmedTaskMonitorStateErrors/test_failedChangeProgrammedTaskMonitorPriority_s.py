"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedChangeProgrammedTaskMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProgrammedTaskMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProgrammedTaskMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProgrammedTaskMonitorPriority
    target = ProgrammedTaskMonitorTarget()
