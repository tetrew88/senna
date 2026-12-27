"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileDisabled
    target = BytesConfigFileTarget()
