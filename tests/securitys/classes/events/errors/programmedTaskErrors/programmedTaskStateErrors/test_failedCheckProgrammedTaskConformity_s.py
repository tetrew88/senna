"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStateErrors.failedCheckProgrammedTaskConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskConformity
    target = ProgrammedTaskTarget()
