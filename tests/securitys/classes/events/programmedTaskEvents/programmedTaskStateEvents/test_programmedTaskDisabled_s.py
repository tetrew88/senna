"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskDisabled
    target = ProgrammedTaskTarget()
