"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileAccessError
    target = BytesConfigFileTarget()
