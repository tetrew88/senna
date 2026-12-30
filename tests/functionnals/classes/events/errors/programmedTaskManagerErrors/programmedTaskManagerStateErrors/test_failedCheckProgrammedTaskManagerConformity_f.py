"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedCheckProgrammedTaskManagerConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProgrammedTaskManagerConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProgrammedTaskManagerConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProgrammedTaskManagerConformity
    target = ProgrammedTaskManagerTarget()
