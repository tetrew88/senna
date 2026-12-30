"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.programmedTaskManagerExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerExpiredError
    target = ProgrammedTaskManagerTarget()
