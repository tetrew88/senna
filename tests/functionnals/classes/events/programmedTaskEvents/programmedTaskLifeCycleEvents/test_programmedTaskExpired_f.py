"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskExpired
    target = ProgrammedTaskTarget()
