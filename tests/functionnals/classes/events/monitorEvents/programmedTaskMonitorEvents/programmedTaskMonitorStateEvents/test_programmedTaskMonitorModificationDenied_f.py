"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorModificationDenied
    target = ProgrammedTaskMonitorTarget()
