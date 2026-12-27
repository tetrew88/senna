"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileRead
    target = BytesConfigFileTarget()
