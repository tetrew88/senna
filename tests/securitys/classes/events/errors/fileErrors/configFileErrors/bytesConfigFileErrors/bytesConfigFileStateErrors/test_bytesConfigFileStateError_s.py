"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileStateError
    target = BytesConfigFileTarget()
