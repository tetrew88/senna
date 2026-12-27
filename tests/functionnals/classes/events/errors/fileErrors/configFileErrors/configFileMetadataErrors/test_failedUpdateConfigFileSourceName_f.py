"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFileSourceName
    target = ConfigFileTarget()
