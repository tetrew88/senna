"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorUnregistered
    target = ProgrammedTaskMonitorTarget()
