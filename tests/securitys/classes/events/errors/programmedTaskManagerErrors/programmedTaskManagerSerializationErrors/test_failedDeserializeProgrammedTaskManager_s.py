"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.failedDeserializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
