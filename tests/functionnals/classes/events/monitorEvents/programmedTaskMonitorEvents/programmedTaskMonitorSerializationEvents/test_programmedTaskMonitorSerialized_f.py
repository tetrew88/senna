"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorSerializationEvents.programmedTaskMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorSerialized
    target = ProgrammedTaskMonitorTarget()
