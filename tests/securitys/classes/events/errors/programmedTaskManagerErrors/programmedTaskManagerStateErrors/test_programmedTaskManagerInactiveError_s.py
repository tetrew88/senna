"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.programmedTaskManagerInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerInactiveError
    target = ProgrammedTaskManagerTarget()
