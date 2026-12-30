"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedResetProgrammedTaskManagerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProgrammedTaskManagerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProgrammedTaskManagerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProgrammedTaskManagerTimeToLive
    target = ProgrammedTaskManagerTarget()
