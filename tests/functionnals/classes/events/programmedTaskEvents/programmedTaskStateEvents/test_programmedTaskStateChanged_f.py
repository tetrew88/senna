"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskStateChanged
    target = ProgrammedTaskTarget()
