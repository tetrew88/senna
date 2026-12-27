"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonConfigFileIdentity
    target = JsonConfigFileTarget()
