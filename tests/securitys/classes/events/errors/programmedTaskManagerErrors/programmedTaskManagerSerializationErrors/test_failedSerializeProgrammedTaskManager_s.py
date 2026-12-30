"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.failedSerializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
