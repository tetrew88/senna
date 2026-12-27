"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileAccessError
    target = BytesConfigFileTarget()
