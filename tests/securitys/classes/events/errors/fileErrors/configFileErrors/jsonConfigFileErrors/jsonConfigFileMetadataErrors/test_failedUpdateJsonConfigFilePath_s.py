"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFilePath
    target = JsonConfigFileTarget()
