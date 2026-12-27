"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileInactiveError
    target = BytesConfigFileTarget()
