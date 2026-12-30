"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorActivated
    target = ProgrammedTaskMonitorTarget()
