"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedResetProgrammedTaskTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProgrammedTaskTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProgrammedTaskTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProgrammedTaskTimeToLive
    target = ProgrammedTaskTarget()
