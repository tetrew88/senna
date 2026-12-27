"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileNotFound
    target = BytesConfigFileTarget()
