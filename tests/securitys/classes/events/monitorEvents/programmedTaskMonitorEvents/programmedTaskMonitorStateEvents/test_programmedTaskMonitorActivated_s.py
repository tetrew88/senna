"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorActivated
    target = ProgrammedTaskMonitorTarget()
