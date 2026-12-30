"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerLockedError
    target = ProgrammedTaskManagerTarget()
