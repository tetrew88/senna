"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskStarted
    target = ProgrammedTaskTarget()
