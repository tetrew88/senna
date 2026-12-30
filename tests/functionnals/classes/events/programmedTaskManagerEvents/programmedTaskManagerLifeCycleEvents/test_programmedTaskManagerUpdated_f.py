"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerUpdated
    target = ProgrammedTaskManagerTarget()
