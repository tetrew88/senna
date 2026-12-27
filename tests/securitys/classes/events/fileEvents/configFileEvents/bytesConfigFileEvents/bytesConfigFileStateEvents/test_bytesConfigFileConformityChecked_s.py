"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileConformityChecked
    target = BytesConfigFileTarget()
