"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileUnlockedError
    target = BytesConfigFileTarget()
