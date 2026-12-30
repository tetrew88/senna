"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorModificationDenied
    target = ProgrammedTaskMonitorTarget()
