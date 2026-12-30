"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskStarted
    target = ProgrammedTaskTarget()
