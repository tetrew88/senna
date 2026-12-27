"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileTagsUpdated
    target = BytesConfigFileTarget()
