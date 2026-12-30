"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskBlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskBlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskBlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskBlocked
    target = ProgrammedTaskTarget()
