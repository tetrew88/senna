"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileTagsEvent
    target = BytesConfigFileTarget()
