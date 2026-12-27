"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileAccessDatetime
    target = FileTarget()
