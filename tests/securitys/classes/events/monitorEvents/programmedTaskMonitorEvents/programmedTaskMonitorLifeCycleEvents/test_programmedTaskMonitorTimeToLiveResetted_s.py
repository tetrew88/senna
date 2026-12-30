"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorTimeToLiveResetted
    target = ProgrammedTaskMonitorTarget()
