"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.bytesConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileSerializationError
    target = BytesConfigFileTarget()
