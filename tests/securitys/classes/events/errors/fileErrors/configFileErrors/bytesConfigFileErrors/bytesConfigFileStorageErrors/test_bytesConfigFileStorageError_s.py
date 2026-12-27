"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.bytesConfigFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileStorageError
    target = BytesConfigFileTarget()
