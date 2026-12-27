"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileTimeToLiveUpdated
    target = JsonConfigFileTarget()
