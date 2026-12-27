"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileChecksumVerified
    target = BytesConfigFileTarget()
