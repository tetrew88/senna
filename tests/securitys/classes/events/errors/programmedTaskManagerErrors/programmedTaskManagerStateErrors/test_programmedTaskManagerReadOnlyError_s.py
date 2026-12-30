"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerReadOnlyError
    target = ProgrammedTaskManagerTarget()
