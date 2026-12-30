"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorCreated
    target = ProgrammedTaskMonitorTarget()
