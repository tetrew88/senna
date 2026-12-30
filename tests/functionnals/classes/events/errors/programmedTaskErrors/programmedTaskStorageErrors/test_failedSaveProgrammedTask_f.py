"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedSaveProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProgrammedTask
    target = ProgrammedTaskTarget()
