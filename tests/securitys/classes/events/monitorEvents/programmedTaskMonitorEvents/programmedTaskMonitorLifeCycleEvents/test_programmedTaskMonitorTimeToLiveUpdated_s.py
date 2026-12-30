"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorTimeToLiveUpdated
    target = ProgrammedTaskMonitorTarget()
