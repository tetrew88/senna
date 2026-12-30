"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerExpired
    target = ProgrammedTaskManagerTarget()
