"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerDisabled
    target = ProgrammedTaskManagerTarget()
