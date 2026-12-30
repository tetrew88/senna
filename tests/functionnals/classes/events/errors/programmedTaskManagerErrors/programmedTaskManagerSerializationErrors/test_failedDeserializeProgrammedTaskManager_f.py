"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerSerializationErrors.failedDeserializeProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
