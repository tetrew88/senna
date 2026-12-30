"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedResetProgrammedTaskManagerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProgrammedTaskManagerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProgrammedTaskManagerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProgrammedTaskManagerTimeToLive
    target = ProgrammedTaskManagerTarget()
