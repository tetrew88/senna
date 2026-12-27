"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileUnregistered
    target = BytesConfigFileTarget()
