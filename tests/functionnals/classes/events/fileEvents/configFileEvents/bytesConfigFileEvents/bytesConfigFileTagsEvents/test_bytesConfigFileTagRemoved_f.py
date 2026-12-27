"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileTagRemoved
    target = BytesConfigFileTarget()
