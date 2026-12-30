"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.programmedTaskMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorMetadataError
    target = ProgrammedTaskMonitorTarget()
