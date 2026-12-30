"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProgrammedTaskManagerSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProgrammedTaskManagerSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProgrammedTaskManagerSourceName
    target = ProgrammedTaskManagerTarget()
