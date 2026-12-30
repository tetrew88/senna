"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorLoaded
    target = ProgrammedTaskMonitorTarget()
