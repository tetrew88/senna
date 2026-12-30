"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerStateError
    target = ProgrammedTaskManagerTarget()
