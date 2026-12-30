"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskStorageErrors.failedSaveProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProgrammedTask
    target = ProgrammedTaskTarget()
