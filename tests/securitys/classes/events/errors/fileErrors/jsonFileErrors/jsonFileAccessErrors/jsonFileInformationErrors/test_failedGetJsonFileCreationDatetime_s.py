"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileCreationDatetime
    target = JsonFileTarget()
