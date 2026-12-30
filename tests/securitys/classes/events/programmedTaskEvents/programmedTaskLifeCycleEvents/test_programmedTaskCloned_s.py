"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskCloned
    target = ProgrammedTaskTarget()
