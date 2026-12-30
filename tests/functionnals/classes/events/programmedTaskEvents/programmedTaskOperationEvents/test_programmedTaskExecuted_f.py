"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskExecuted import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskExecuted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskExecuted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskExecuted
    target = ProgrammedTaskTarget()
