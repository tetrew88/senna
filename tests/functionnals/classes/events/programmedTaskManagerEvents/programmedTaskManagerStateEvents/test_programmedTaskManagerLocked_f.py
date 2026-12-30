"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerLocked
    target = ProgrammedTaskManagerTarget()
