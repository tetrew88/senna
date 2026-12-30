"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedResetProgrammedTaskTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProgrammedTaskTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProgrammedTaskTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProgrammedTaskTimeToLive
    target = ProgrammedTaskTarget()
