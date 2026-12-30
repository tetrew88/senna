"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedUpdateProgrammedTaskMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskMonitorTimeToLive
    target = ProgrammedTaskMonitorTarget()
