"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileKeys
    target = JsonConfigFileTarget()
