"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerPriorityError
    target = ProgrammedTaskManagerTarget()
