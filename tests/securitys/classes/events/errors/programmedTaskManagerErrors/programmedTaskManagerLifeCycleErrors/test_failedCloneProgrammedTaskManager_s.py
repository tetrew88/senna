"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedCloneProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProgrammedTaskManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProgrammedTaskManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
