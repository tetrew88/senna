"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorAccessEvent
    target = ProgrammedTaskMonitorTarget()
