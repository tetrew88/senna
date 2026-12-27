"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileKeys
    target = ConfigFileTarget()
