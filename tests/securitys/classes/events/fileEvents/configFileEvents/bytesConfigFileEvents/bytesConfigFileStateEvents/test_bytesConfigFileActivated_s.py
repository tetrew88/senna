"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileActivated
    target = BytesConfigFileTarget()
