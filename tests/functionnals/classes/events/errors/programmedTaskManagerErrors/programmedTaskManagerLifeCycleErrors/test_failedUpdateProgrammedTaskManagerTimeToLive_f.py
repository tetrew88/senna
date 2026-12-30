"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedUpdateProgrammedTaskManagerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskManagerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskManagerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskManagerTimeToLive
    target = ProgrammedTaskManagerTarget()
