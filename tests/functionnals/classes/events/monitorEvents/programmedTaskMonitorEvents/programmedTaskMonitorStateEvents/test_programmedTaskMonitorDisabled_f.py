"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorDisabled
    target = ProgrammedTaskMonitorTarget()
