"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileDirectory
    target = JsonConfigFileTarget()
