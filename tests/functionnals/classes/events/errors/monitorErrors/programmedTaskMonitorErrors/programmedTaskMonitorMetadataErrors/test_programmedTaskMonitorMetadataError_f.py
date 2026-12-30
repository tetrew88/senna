"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.programmedTaskMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorMetadataError
    target = ProgrammedTaskMonitorTarget()
