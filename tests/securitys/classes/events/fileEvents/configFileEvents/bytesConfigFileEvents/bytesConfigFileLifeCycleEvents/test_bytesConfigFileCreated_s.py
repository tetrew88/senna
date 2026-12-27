"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileCreated
    target = BytesConfigFileTarget()
