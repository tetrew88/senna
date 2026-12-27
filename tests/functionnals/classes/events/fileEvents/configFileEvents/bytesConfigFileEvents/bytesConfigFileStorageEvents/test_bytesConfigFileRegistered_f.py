"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileRegistered
    target = BytesConfigFileTarget()
