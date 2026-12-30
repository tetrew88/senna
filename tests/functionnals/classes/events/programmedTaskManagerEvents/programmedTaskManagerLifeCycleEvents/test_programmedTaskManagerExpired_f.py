"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerExpired
    target = ProgrammedTaskManagerTarget()
