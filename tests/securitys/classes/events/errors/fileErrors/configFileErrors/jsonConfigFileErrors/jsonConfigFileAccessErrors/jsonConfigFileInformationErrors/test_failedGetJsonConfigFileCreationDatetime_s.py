"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileCreationDatetime
    target = JsonConfigFileTarget()
