"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.programmedTaskMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorTagsError
    target = ProgrammedTaskMonitorTarget()
