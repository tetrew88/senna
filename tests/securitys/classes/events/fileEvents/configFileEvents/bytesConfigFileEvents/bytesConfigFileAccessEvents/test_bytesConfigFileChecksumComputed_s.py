"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileChecksumComputed
    target = BytesConfigFileTarget()
