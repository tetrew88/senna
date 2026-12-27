"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFileRequiredKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFileRequiredKeys
    target = JsonConfigFileTarget()
