"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileSerialized
    target = BytesConfigFileTarget()
