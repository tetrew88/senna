"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileSaved
    target = BytesConfigFileTarget()
