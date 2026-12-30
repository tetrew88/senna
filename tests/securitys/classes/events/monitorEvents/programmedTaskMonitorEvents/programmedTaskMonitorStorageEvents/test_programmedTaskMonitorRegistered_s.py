"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorRegistered
    target = ProgrammedTaskMonitorTarget()
