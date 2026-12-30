"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedChangeProgrammedTaskMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProgrammedTaskMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProgrammedTaskMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProgrammedTaskMonitorPriority
    target = ProgrammedTaskMonitorTarget()
