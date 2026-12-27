"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFileModificationDatetime
    target = FileTarget()
