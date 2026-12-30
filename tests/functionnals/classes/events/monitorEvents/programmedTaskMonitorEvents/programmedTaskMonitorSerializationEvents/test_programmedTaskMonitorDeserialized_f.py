"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorSerializationEvents.programmedTaskMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorDeserialized
    target = ProgrammedTaskMonitorTarget()
