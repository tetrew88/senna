"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorLoaded
    target = ProgrammedTaskMonitorTarget()
