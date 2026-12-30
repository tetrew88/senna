"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.programmedTaskLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskLifeCycleError
    target = ProgrammedTaskTarget()
