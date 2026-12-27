"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileCloned
    target = BytesConfigFileTarget()
