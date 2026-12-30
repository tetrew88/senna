"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskMissed import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMissed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMissed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMissed
    target = ProgrammedTaskTarget()
