"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerInactiveError
    target = ProgrammedTaskManagerTarget()
