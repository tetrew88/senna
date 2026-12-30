"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStorageEvents.programmedTaskMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorRegistered
    target = ProgrammedTaskMonitorTarget()
