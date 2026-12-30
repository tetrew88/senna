"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorUnregistered
    target = ProgrammedTaskMonitorTarget()
