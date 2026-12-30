"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedCheckProgrammedTaskManagerConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProgrammedTaskManagerConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProgrammedTaskManagerConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProgrammedTaskManagerConformity
    target = ProgrammedTaskManagerTarget()
