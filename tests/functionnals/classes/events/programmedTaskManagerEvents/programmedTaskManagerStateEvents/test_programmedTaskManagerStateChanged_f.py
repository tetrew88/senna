"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerStateChanged
    target = ProgrammedTaskManagerTarget()
