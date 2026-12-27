"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileTimeToLiveResetted
    target = JsonConfigFileTarget()
