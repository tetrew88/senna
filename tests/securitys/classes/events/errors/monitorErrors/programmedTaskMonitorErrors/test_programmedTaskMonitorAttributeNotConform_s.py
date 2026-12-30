"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorAttributeNotConform
    target = ProgrammedTaskMonitorTarget()
