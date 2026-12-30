"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskCloned
    target = ProgrammedTaskTarget()
