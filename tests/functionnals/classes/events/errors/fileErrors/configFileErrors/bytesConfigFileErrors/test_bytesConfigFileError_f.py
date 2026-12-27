"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileError
    target = BytesConfigFileTarget()
