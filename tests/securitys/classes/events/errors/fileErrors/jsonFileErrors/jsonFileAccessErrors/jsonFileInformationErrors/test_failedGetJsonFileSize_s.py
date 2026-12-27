"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileSize
    target = JsonFileTarget()
