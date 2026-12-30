"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskExpired
    target = ProgrammedTaskTarget()
