"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileExtension
    target = JsonConfigFileTarget()
