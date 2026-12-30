"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.failedSerializeProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProgrammedTask
    target = ProgrammedTaskTarget()
