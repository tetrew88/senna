"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorEvent
    target = ProgrammedTaskMonitorTarget()
