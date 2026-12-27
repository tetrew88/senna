"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedInitializeFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeFile
    target = FileTarget()
