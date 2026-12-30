"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerLifeCycleErrors.failedCloneProgrammedTaskManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneProgrammedTaskManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneProgrammedTaskManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneProgrammedTaskManager
    target = ProgrammedTaskManagerTarget()
