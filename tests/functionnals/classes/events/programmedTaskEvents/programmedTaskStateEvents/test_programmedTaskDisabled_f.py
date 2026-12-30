"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskDisabled
    target = ProgrammedTaskTarget()
