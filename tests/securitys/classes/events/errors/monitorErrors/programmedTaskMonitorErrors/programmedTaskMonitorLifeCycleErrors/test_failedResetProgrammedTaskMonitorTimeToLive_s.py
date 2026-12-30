"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedResetProgrammedTaskMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProgrammedTaskMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProgrammedTaskMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProgrammedTaskMonitorTimeToLive
    target = ProgrammedTaskMonitorTarget()
