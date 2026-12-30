"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorTimeToLiveResetted
    target = ProgrammedTaskMonitorTarget()
