"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedResetProgrammedTaskMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProgrammedTaskMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProgrammedTaskMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProgrammedTaskMonitorTimeToLive
    target = ProgrammedTaskMonitorTarget()
