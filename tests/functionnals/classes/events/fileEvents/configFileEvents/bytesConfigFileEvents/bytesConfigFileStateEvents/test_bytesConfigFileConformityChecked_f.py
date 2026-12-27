"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileConformityChecked
    target = BytesConfigFileTarget()
