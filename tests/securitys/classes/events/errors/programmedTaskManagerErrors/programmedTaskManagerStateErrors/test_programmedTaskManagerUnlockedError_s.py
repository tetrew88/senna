"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerUnlockedError
    target = ProgrammedTaskManagerTarget()
