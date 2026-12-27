"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateConfigFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateConfigFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateConfigFileIdentity
    target = ConfigFileTarget()
