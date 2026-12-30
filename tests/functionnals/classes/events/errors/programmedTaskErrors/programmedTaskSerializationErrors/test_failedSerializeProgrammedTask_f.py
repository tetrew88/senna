"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskSerializationErrors.failedSerializeProgrammedTask import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProgrammedTask_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProgrammedTask

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProgrammedTask
    target = ProgrammedTaskTarget()
