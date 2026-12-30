"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorStateChanged
    target = ProgrammedTaskMonitorTarget()
