"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileTimeToLiveResetted
    target = JsonConfigFileTarget()
