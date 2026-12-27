"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileTimeToLiveUpdated
    target = JsonConfigFileTarget()
