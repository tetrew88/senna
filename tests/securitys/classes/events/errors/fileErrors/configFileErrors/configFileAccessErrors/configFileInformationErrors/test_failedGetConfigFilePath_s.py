"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFilePath
    target = ConfigFileTarget()
