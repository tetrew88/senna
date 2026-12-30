"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.programmedTaskExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskExpiredError
    target = ProgrammedTaskTarget()
