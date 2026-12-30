"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskBlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskBlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskBlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskBlocked
    target = ProgrammedTaskTarget()
