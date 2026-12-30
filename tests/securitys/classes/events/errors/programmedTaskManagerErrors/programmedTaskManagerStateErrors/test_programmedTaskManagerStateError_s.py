"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerStateError
    target = ProgrammedTaskManagerTarget()
