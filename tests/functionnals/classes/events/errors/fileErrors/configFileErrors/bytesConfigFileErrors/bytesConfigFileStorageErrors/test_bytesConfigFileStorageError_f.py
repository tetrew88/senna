"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.bytesConfigFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileStorageError
    target = BytesConfigFileTarget()
