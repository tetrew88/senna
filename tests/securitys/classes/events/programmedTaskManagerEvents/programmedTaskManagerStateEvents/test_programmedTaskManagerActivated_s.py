"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerActivated
    target = ProgrammedTaskManagerTarget()
