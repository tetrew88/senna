"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskMissed import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMissed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMissed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMissed
    target = ProgrammedTaskTarget()
