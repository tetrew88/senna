"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileTagsUpdated
    target = BytesConfigFileTarget()
