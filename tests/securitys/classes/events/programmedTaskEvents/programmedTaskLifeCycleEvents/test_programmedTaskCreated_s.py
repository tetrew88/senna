"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskCreated
    target = ProgrammedTaskTarget()
