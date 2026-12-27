"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileTimeToLiveUpdated
    target = BytesConfigFileTarget()
