"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorDisabled
    target = ProgrammedTaskMonitorTarget()
