"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskActivated
    target = ProgrammedTaskTarget()
