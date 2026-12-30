"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskStateChanged
    target = ProgrammedTaskTarget()
