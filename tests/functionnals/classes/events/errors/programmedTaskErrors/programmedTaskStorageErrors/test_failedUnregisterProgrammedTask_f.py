"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedUnregisterProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProgrammedTask
    target = ProgrammedTaskTarget()
