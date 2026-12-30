"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorNotConform
    target = ProgrammedTaskMonitorTarget()
