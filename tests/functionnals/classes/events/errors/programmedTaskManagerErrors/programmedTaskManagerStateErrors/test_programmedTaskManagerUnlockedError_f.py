"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerUnlockedError
    target = ProgrammedTaskManagerTarget()
