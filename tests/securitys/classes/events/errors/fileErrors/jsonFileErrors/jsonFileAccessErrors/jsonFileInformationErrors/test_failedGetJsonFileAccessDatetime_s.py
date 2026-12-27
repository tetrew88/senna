"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileAccessDatetime
    target = JsonFileTarget()
