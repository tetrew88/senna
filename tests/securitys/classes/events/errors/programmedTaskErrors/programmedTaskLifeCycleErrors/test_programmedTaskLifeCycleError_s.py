"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.programmedTaskLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskLifeCycleError
    target = ProgrammedTaskTarget()
