"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorUpdated
    target = ProgrammedTaskMonitorTarget()
