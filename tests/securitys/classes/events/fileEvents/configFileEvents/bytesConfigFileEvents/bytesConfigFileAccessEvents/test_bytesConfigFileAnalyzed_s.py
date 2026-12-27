"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileAnalyzed
    target = BytesConfigFileTarget()
