"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskUpdated
    target = ProgrammedTaskTarget()
