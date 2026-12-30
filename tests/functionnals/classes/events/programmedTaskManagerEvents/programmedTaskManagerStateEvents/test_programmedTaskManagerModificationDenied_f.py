"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerStateEvents.programmedTaskManagerModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerModificationDenied
    target = ProgrammedTaskManagerTarget()
