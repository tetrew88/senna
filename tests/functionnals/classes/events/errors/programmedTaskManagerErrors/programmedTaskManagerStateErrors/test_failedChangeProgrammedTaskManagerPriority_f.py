"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerStateErrors.failedChangeProgrammedTaskManagerPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProgrammedTaskManagerPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProgrammedTaskManagerPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProgrammedTaskManagerPriority
    target = ProgrammedTaskManagerTarget()
