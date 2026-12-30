"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskStateEvents.programmedTaskModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskModificationDenied
    target = ProgrammedTaskTarget()
