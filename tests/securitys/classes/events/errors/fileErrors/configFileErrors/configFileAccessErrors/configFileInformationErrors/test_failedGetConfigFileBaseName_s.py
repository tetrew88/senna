"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileBaseName
    target = ConfigFileTarget()
