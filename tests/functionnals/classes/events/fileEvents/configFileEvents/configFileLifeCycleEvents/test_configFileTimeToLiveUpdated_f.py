"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileTimeToLiveUpdated
    target = ConfigFileTarget()
