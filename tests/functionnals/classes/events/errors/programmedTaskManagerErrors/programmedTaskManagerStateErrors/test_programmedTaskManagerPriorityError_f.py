"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerPriorityError
    target = ProgrammedTaskManagerTarget()
