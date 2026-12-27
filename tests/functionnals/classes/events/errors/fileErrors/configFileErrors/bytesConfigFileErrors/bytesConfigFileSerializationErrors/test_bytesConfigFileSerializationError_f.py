"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileSerializationErrors.bytesConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileSerializationError
    target = BytesConfigFileTarget()
