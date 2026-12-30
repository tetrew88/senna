"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskCreated
    target = ProgrammedTaskTarget()
