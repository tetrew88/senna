"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorStorageEvent
    target = ProgrammedTaskMonitorTarget()
