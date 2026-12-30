"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorUpdated
    target = ProgrammedTaskMonitorTarget()
