"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.failedDeserializeProgrammedTask import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProgrammedTask_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProgrammedTask

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProgrammedTask
    target = ProgrammedTaskTarget()
