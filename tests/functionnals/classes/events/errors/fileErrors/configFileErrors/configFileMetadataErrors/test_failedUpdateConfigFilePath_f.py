"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFilePath
    target = ConfigFileTarget()
