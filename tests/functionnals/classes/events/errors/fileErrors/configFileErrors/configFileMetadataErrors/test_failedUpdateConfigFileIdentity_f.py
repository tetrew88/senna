"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFileIdentity
    target = ConfigFileTarget()
