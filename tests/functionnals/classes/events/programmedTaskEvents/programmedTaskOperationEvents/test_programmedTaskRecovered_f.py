"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskRecovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskRecovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskRecovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskRecovered
    target = ProgrammedTaskTarget()
