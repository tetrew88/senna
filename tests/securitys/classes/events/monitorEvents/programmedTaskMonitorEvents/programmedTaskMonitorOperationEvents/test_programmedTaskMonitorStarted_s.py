"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorStarted
    target = ProgrammedTaskMonitorTarget()
