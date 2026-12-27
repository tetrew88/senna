"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedCloneFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneFile
    target = FileTarget()
