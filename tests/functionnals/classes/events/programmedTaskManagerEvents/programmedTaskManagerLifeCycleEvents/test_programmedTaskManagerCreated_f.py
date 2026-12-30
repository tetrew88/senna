"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerCreated
    target = ProgrammedTaskManagerTarget()
