"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileTagAdded
    target = BytesConfigFileTarget()
