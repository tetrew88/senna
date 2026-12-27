"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileUnlockedError
    target = BytesConfigFileTarget()
