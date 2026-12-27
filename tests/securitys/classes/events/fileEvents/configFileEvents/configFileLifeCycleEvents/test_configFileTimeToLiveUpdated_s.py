"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileTimeToLiveUpdated
    target = ConfigFileTarget()
