"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskRecovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskRecovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskRecovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskRecovered
    target = ProgrammedTaskTarget()
