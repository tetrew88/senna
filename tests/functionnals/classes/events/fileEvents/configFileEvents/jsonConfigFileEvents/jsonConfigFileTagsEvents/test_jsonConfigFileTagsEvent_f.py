"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileTagsEvent
    target = JsonConfigFileTarget()
