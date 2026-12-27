"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFileIdentity
    target = JsonConfigFileTarget()
