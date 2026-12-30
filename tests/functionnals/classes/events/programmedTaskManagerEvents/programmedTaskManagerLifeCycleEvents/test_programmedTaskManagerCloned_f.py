"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerCloned
    target = ProgrammedTaskManagerTarget()
