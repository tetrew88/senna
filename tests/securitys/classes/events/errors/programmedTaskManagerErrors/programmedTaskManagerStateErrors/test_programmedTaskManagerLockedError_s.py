"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerLockedError
    target = ProgrammedTaskManagerTarget()
