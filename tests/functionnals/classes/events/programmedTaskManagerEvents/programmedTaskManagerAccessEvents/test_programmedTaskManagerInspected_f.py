"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerAccessEvents.programmedTaskManagerInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerInspected
    target = ProgrammedTaskManagerTarget()
