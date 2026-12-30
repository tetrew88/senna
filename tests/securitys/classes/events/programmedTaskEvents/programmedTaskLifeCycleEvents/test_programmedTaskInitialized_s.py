"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskInitialized
    target = ProgrammedTaskTarget()
