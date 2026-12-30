"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorOperationEvent
    target = ProgrammedTaskMonitorTarget()
