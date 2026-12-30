"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.failedSerializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
