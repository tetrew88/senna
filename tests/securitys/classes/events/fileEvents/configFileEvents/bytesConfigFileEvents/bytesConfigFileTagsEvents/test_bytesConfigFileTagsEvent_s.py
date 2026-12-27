"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileTagsEvent
    target = BytesConfigFileTarget()
