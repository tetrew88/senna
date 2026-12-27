"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedCreateFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateFile
    target = FileTarget()
