"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.bytesConfigFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileTagsError
    target = BytesConfigFileTarget()
