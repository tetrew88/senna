"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskUpdated
    target = ProgrammedTaskTarget()
