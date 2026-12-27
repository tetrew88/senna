"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileDirectory
    target = FileTarget()
