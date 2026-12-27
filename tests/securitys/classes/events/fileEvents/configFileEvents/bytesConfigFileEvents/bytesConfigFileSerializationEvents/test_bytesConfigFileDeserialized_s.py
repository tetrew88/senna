"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileDeserialized
    target = BytesConfigFileTarget()
