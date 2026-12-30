"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorSerializationEvents.programmedTaskMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorSerialized
    target = ProgrammedTaskMonitorTarget()
