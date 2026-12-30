"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.programmedTaskManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerLifeCycleError
    target = ProgrammedTaskManagerTarget()
