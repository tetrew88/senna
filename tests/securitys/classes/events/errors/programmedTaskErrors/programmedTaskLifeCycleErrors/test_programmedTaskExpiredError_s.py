"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.programmedTaskExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskExpiredError
    target = ProgrammedTaskTarget()
