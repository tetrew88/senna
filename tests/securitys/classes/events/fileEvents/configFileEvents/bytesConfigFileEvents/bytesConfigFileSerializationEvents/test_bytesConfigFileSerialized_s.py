"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileSerialized
    target = BytesConfigFileTarget()
