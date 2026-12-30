"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedChangeProgrammedTaskManagerPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProgrammedTaskManagerPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProgrammedTaskManagerPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProgrammedTaskManagerPriority
    target = ProgrammedTaskManagerTarget()
