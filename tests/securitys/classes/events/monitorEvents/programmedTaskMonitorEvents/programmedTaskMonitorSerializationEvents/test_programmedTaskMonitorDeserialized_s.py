"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorSerializationEvents.programmedTaskMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorDeserialized
    target = ProgrammedTaskMonitorTarget()
