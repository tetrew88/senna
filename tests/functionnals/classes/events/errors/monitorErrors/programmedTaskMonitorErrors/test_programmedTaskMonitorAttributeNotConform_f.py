"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorAttributeNotConform
    target = ProgrammedTaskMonitorTarget()
