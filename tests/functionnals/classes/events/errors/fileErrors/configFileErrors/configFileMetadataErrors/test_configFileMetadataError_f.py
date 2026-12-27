"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.configFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileMetadataError
    target = ConfigFileTarget()
