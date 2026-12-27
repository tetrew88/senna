"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileLockedError
    target = BytesConfigFileTarget()
