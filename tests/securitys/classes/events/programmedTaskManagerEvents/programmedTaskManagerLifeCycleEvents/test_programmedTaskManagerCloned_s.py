"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerCloned
    target = ProgrammedTaskManagerTarget()
