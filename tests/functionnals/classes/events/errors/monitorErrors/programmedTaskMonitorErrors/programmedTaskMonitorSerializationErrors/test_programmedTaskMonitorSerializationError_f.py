"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.programmedTaskMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorSerializationError
    target = ProgrammedTaskMonitorTarget()
