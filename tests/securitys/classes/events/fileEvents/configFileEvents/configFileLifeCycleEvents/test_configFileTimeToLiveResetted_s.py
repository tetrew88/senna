"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileTimeToLiveResetted
    target = ConfigFileTarget()
