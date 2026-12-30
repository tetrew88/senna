"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedUpdateProgrammedTaskMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskMonitorTimeToLive
    target = ProgrammedTaskMonitorTarget()
