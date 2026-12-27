"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedUpdateFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFile
    target = FileTarget()
