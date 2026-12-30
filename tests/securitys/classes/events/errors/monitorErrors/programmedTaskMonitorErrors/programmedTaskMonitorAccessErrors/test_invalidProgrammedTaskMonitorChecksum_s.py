"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.invalidProgrammedTaskMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProgrammedTaskMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProgrammedTaskMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProgrammedTaskMonitorChecksum
    target = ProgrammedTaskMonitorTarget()
