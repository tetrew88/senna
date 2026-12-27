"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileTagsEvent
    target = ConfigFileTarget()
