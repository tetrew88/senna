"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileRealPath
    target = JsonConfigFileTarget()
