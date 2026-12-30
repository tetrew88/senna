"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedUnregisterProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProgrammedTask
    target = ProgrammedTaskTarget()
