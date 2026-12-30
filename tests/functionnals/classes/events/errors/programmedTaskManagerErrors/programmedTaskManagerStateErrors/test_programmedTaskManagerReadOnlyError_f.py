"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerReadOnlyError
    target = ProgrammedTaskManagerTarget()
