"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedCheckProgrammedTaskConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskConformity
    target = ProgrammedTaskTarget()
