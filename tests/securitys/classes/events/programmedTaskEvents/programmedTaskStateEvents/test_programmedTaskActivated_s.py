"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskActivated
    target = ProgrammedTaskTarget()
