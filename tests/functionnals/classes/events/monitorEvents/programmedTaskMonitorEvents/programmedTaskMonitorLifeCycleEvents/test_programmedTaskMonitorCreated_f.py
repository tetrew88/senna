"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorCreated
    target = ProgrammedTaskMonitorTarget()
