"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerStateChanged
    target = ProgrammedTaskManagerTarget()
