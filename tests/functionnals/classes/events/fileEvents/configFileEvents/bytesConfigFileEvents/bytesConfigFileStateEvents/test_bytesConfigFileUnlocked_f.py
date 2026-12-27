"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileUnlocked
    target = BytesConfigFileTarget()
