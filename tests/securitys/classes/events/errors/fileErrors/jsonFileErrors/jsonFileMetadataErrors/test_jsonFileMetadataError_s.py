"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.jsonFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileMetadataError
    target = JsonFileTarget()
