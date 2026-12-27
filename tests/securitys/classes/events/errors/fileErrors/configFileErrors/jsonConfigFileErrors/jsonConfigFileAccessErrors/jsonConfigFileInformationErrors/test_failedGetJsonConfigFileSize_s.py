"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileSize
    target = JsonConfigFileTarget()
