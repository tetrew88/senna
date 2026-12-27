"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileLength import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileLength_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileLength

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileLength
    target = JsonConfigFileTarget()
