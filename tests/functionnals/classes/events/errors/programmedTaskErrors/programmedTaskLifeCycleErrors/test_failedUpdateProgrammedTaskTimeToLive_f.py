"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedUpdateProgrammedTaskTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskTimeToLive
    target = ProgrammedTaskTarget()
