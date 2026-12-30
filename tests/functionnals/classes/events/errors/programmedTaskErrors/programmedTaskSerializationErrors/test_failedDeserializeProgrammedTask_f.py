"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.failedDeserializeProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProgrammedTask
    target = ProgrammedTaskTarget()
