"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileInspected
    target = BytesConfigFileTarget()
