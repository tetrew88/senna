"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFilePath
    target = JsonConfigFileTarget()
