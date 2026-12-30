"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.programmedTaskManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerLifeCycleError
    target = ProgrammedTaskManagerTarget()
