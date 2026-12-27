"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileTagAdded
    target = BytesConfigFileTarget()
