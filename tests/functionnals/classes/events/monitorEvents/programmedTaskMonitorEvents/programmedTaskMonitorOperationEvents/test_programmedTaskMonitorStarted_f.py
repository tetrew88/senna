"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorStarted
    target = ProgrammedTaskMonitorTarget()
