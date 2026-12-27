"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileCreationDatetime
    target = FileTarget()
