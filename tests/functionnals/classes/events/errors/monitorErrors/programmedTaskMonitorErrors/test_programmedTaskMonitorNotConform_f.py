"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorNotConform
    target = ProgrammedTaskMonitorTarget()
