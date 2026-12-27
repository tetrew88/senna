"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileAccessDatetime
    target = JsonConfigFileTarget()
