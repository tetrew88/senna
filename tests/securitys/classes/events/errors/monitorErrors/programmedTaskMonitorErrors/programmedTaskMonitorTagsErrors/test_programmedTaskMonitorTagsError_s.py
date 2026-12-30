"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.programmedTaskMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorTagsError
    target = ProgrammedTaskMonitorTarget()
