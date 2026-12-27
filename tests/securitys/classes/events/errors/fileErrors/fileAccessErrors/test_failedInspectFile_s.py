"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedInspectFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectFile
    target = FileTarget()
