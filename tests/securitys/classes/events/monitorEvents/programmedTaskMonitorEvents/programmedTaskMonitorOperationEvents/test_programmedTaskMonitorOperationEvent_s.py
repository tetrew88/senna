"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorOperationEvent
    target = ProgrammedTaskMonitorTarget()
