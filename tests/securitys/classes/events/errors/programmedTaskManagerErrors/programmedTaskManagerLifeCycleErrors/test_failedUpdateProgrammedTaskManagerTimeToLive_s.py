"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedUpdateProgrammedTaskManagerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProgrammedTaskManagerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProgrammedTaskManagerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProgrammedTaskManagerTimeToLive
    target = ProgrammedTaskManagerTarget()
