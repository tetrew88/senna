"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerActiveError
    target = ProgrammedTaskManagerTarget()
