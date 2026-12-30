"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.programmedTaskMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorSerializationError
    target = ProgrammedTaskMonitorTarget()
