"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileDeserialized
    target = BytesConfigFileTarget()
