"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileTagRemoved
    target = BytesConfigFileTarget()
