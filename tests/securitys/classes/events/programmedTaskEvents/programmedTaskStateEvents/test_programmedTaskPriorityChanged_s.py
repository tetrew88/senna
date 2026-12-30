"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskPriorityChanged
    target = ProgrammedTaskTarget()
