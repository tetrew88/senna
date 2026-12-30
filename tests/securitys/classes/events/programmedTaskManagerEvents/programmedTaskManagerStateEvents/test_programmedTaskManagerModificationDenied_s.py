"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerModificationDenied
    target = ProgrammedTaskManagerTarget()
