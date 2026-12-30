"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskPriorityChanged
    target = ProgrammedTaskTarget()
