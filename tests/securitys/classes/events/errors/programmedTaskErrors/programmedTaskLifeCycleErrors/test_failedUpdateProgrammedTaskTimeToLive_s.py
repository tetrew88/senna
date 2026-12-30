"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskLifeCycleErrors.failedUpdateProgrammedTaskTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskTimeToLive
    target = ProgrammedTaskTarget()
