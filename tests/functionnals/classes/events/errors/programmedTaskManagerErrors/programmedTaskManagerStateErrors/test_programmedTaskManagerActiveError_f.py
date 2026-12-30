"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerActiveError
    target = ProgrammedTaskManagerTarget()
