"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskExecuted import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskExecuted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskExecuted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskExecuted
    target = ProgrammedTaskTarget()
