"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskInitialized
    target = ProgrammedTaskTarget()
