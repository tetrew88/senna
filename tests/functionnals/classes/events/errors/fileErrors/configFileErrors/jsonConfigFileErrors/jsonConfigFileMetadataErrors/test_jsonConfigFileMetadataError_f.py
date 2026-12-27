"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.jsonConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileMetadataError
    target = JsonConfigFileTarget()
