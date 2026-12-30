"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorAccessEvents.programmedTaskMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorAccessEvent
    target = ProgrammedTaskMonitorTarget()
