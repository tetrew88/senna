"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorExpired
    target = ProgrammedTaskMonitorTarget()
