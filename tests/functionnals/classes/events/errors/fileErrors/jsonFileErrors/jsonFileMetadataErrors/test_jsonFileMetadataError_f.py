"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.jsonFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileMetadataError
    target = JsonFileTarget()
