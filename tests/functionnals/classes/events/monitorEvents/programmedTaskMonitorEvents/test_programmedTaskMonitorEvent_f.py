"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorEvent
    target = ProgrammedTaskMonitorTarget()
