"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileModificationDatetime
    target = JsonFileTarget()
