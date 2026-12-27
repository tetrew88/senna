"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileLoaded
    target = BytesConfigFileTarget()
