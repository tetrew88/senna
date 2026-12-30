"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerUpdated
    target = ProgrammedTaskManagerTarget()
