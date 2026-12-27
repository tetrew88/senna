"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonConfigFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonConfigFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonConfigFileSourceName
    target = JsonConfigFileTarget()
