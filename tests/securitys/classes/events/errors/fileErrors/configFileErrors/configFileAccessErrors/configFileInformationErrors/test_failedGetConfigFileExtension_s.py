"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileExtension
    target = ConfigFileTarget()
