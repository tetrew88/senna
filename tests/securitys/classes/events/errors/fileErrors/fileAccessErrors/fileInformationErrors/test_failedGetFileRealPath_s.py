"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileRealPath
    target = FileTarget()
