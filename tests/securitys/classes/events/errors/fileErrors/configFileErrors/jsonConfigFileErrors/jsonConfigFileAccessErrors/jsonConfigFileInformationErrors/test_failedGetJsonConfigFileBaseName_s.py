"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileBaseName
    target = JsonConfigFileTarget()
