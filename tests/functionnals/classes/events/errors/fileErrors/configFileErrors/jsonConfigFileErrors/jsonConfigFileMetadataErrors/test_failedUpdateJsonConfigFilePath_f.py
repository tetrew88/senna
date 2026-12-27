"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonConfigFilePath
    target = JsonConfigFileTarget()
